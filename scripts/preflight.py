#!/usr/bin/env python3
"""Read-only GitHub publication gates. Requires an Administration:read token.

Only an HTTP 404 means a free release/tag; authorization errors and outages stop
publication. Does not alter GitHub settings or claim an atomic settings lock.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable

MAX_RESPONSE = 1024 * 1024
Get = Callable[[str], tuple[int, object]]


def validate_repository(repository: str) -> None:
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,99}/[A-Za-z0-9][A-Za-z0-9_.-]{0,99}', repository):
        raise ValueError('repository must be OWNER/REPO, not a URL or path')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('GitHub redirect refused; configure the canonical repository')


def api_client(repository: str) -> Get:
    validate_repository(repository)
    token = os.environ.get('GH_TOKEN', '')
    if not token or any(c.isspace() for c in token):
        raise ValueError('GH_TOKEN must contain a repository-scoped Administration:read credential')
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())

    def get(path: str) -> tuple[int, object]:
        request = urllib.request.Request(
            f'https://api.github.com/repos/{repository}{path}',
            headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                     'X-GitHub-Api-Version': '2026-03-10', 'User-Agent': 'OpenPreprint-Kit'},
            method='GET')
        try:
            response = opener.open(request, timeout=30)
        except urllib.error.HTTPError as exc:
            response = exc
        except (urllib.error.URLError, TimeoutError):
            raise ValueError('GitHub API unavailable; publication stopped') from None
        with response:
            status = response.code
            raw = response.read(MAX_RESPONSE + 1)
        if len(raw) > MAX_RESPONSE:
            raise ValueError('GitHub response exceeds size limit')
        try:
            return status, json.loads(raw)
        except (ValueError, UnicodeError):
            raise ValueError(f'GitHub returned invalid JSON (HTTP {status}); publication stopped') from None
    return get


def require_object(get: Get, path: str) -> dict:
    status, data = get(path)
    if status != 200 or not isinstance(data, dict):
        raise ValueError(f'cannot confirm {path or "repository"} (HTTP {status})')
    return data


def require_immutable(get: Get, attempts: int = 6, delay_seconds: float = 1.0) -> None:
    """Read immutable-releases with a bounded retry.

    GitHub applies the PUT-enable read-back with eventual consistency: a
    GET immediately after PUT /immutable-releases has been observed to return
    enabled != true on a freshly created repository. Retry a bounded number of
    times; HTTP errors and a persistent disabled/missing setting still stop
    publication exactly as before.
    """
    attempts = max(1, attempts)
    for attempt in range(attempts):
        status, data = get('/immutable-releases')
        if status != 200:
            raise ValueError(f'cannot confirm /immutable-releases (HTTP {status})')
        if isinstance(data, dict) and data.get('enabled') is True:
            return
        if attempt + 1 < attempts:
            time.sleep(delay_seconds)
    raise ValueError('immutable releases are not enabled; publication stopped')


def resolve_tag_commit(get: Get, version: str, max_depth: int = 5) -> str:
    """Resolve a lightweight or annotated tag to its commit without guessing."""
    path = '/git/ref/tags/' + urllib.parse.quote(version, safe='')
    status, data = get(path)
    if status != 200 or not isinstance(data, dict):
        raise ValueError(f'cannot confirm tag ref {version} (HTTP {status})')
    obj = data.get('object')
    seen: set[str] = set()
    for _ in range(max_depth):
        if not isinstance(obj, dict):
            raise ValueError(f'tag ref {version} has an invalid Git object')
        kind, sha = obj.get('type'), obj.get('sha')
        if not isinstance(sha, str) or not re.fullmatch(r'[0-9a-f]{40}', sha):
            raise ValueError(f'tag ref {version} has an invalid Git object SHA')
        if kind == 'commit':
            return sha
        if kind != 'tag' or sha in seen:
            raise ValueError(f'tag ref {version} is not a valid commit or annotated tag chain')
        seen.add(sha)
        status, tag = get('/git/tags/' + sha)
        if status != 200 or not isinstance(tag, dict):
            raise ValueError(f'cannot resolve annotated tag {version} (HTTP {status})')
        obj = tag.get('object')
    raise ValueError(f'tag ref {version} exceeds the annotated tag depth limit')


def verify_tag_target(repository: str, version: str, commit: str, get: Get) -> dict:
    """Require a public tag to resolve to the exact candidate commit."""
    validate_repository(repository)
    if not re.fullmatch(r'v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){0,2}', version) or not any(int(x) for x in version[1:].split('.')):
        raise ValueError('invalid or draft release version')
    if not re.fullmatch(r'[0-9a-f]{40}', commit):
        raise ValueError('expected a complete lowercase source commit SHA')
    target = resolve_tag_commit(get, version)
    if target != commit:
        raise ValueError('tag does not resolve to the exact candidate source commit')
    return {'status': 'PASS', 'repository': repository, 'version': version,
            'commit': commit, 'tag_commit': target, 'publication_performed': False}


def preflight(repository: str, version: str, commit: str, get: Get) -> dict:
    validate_repository(repository)
    if not re.fullmatch(r'v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){0,2}', version) or not any(int(x) for x in version[1:].split('.')):
        raise ValueError('invalid or draft release version')
    if not re.fullmatch(r'[0-9a-f]{40}', commit):
        raise ValueError('expected a complete lowercase source commit SHA')
    repo = require_object(get, '')
    if repo.get('private') is not False:
        raise ValueError('repository must be public')
    branch = repo.get('default_branch')
    if not isinstance(branch, str) or not branch:
        raise ValueError('default branch is unknown')
    require_immutable(get)
    head = require_object(get, '/commits/' + urllib.parse.quote(branch, safe=''))
    if head.get('sha') != commit:
        raise ValueError('default branch moved; inspect changes and restart from its current commit')
    release_path = f'/releases/tags/{version}'
    status, _ = get(release_path)
    if status != 404:
        raise ValueError(f'version is occupied or cannot be checked (HTTP {status}): {release_path}')
    tag_path = f'/git/ref/tags/{version}'
    status, _ = get(tag_path)
    if status == 200:
        # A previous interrupted attempt may have created the exact tag before
        # failing to create its draft. Resuming is safe only when that tag is
        # already bound to this reviewed commit and no Release exists.
        if resolve_tag_commit(get, version) != commit:
            raise ValueError('version tag already exists at a different source commit')
    elif status != 404:
        raise ValueError(f'version is occupied or cannot be checked (HTTP {status}): {tag_path}')
    return {'status': 'PASS', 'repository': repository, 'version': version,
            'commit': commit, 'immutable': True, 'publication_performed': False}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', required=True)
    parser.add_argument('--version')
    parser.add_argument('--commit')
    parser.add_argument('--immutable-only', action='store_true')
    parser.add_argument('--verify-tag', action='store_true',
                        help='require the existing tag to resolve to --commit')
    args = parser.parse_args()
    try:
        get = api_client(args.repository)
        if args.immutable_only:
            require_immutable(get)
            result = {'status': 'PASS', 'immutable': True, 'publication_performed': False}
        elif args.verify_tag:
            if args.version is None or args.commit is None:
                raise ValueError('--version and --commit are required with --verify-tag')
            result = verify_tag_target(args.repository, args.version, args.commit, get)
        else:
            if args.version is None or args.commit is None:
                raise ValueError('--version and --commit are required')
            result = preflight(args.repository, args.version, args.commit, get)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (OSError, ValueError, TypeError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
