#!/usr/bin/env python3
"""Build and verify the Kit's software-source release bundle.

This is separate from prepare_release.py, which builds a paper/preprint bundle.
Software bundle time evidence timestamps software-manifest.json under an
explicit caller-supplied RFC 3161 policy. Publication is handled only by the
manual GitHub Actions workflow.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import stat
import urllib.error
import urllib.request
import unicodedata
import zipfile
from urllib.parse import urlsplit

from timestamp import load_policy, make_query_for_digest, post_query, verify_digest

VERSION_RE = re.compile(r'v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\Z', re.ASCII)
SHA_RE = re.compile(r'[0-9a-f]{40}\Z', re.ASCII)
HEX_RE = re.compile(r'[0-9a-f]{64}\Z', re.ASCII)
REPO_RE = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,99}/[A-Za-z0-9][A-Za-z0-9_.-]{0,99}\Z', re.ASCII)
MAX_ASSET = 512 * 1024 * 1024
MAX_ARCHIVE_ENTRIES = 100_000
MAX_ARCHIVE_EXPANDED = 2 * 1024 * 1024 * 1024
MANIFEST = 'software-manifest.json'
ARCHIVE_TEMPLATE = 'openpreprint-kit-{version}-source.zip'
NOTES_TEMPLATE = 'RELEASE_NOTES_{version}.md'
TIMESTAMP_FILES = {'timestamp.tsq', 'timestamp.tsr'}
SUMS = 'SHA256SUMS'


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        while block := stream.read(1024 * 1024):
            h.update(block)
    return h.hexdigest()


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def _regular(path: Path, limit: int = MAX_ASSET) -> bytes:
    if path.is_symlink() or not path.is_file() or path.stat().st_size > limit:
        raise ValueError('expected bounded regular non-symlink file: ' + path.name)
    with path.open('rb') as stream:
        data = stream.read(limit + 1)
    if not data or len(data) > limit:
        raise ValueError('empty or oversized software release asset: ' + path.name)
    return data


def _validate_source_archive(path: Path, version: str) -> None:
    """Reject unsafe or malformed paths in the generated source archive."""
    prefix = f'openpreprint-kit-{version}/'
    try:
        with zipfile.ZipFile(path) as archive:
            entries = archive.infolist()
            if not entries or len(entries) > MAX_ARCHIVE_ENTRIES:
                raise ValueError('source archive has an invalid entry count')
            seen: set[str] = set()
            portable_paths: dict[tuple[str, ...], bool] = {}
            portable_spellings: dict[tuple[str, ...], tuple[str, ...]] = {}
            expanded = 0
            for entry in entries:
                name = entry.filename
                parts = name.rstrip('/').split('/')
                portable_parts = tuple(unicodedata.normalize('NFKC', part).casefold()
                                       for part in parts)
                is_directory = entry.is_dir()
                original_parts = tuple(parts)
                windows_unsafe = any(
                    (part.endswith((' ', '.'))
                     or any(ord(char) < 32 or char in '<>:"|?*' for char in part)
                     or unicodedata.normalize('NFKC', part.split('.', 1)[0].rstrip(' .')).upper()
                     in {'CON', 'PRN', 'AUX', 'NUL', *(f'COM{i}' for i in range(1, 10)),
                         *(f'LPT{i}' for i in range(1, 10))})
                    for part in parts)
                if (not isinstance(name, str) or not name.startswith(prefix)
                        or name.startswith('/') or '\\' in name or '\x00' in name
                        or any(part in ('', '.', '..') for part in parts)
                        or windows_unsafe or name in seen or portable_parts in portable_paths):
                    raise ValueError('source archive contains an unsafe or duplicate path')
                if any(not portable_paths[portable_parts[:length]]
                       for length in range(1, len(portable_parts))
                       if portable_parts[:length] in portable_paths):
                    raise ValueError('source archive contains an unsafe or duplicate path')
                if (not is_directory and any(existing[:len(portable_parts)] == portable_parts
                                             for existing in portable_paths)):
                    raise ValueError('source archive contains an unsafe or duplicate path')
                for length in range(1, len(portable_parts) + 1):
                    normalized_prefix = portable_parts[:length]
                    original_prefix = original_parts[:length]
                    if (normalized_prefix in portable_spellings
                            and portable_spellings[normalized_prefix] != original_prefix):
                        raise ValueError('source archive contains an unsafe or duplicate path')
                    portable_spellings[normalized_prefix] = original_prefix
                seen.add(name)
                portable_paths[portable_parts] = is_directory
                if entry.file_size < 0 or entry.file_size > MAX_ARCHIVE_EXPANDED - expanded:
                    raise ValueError('source archive expanded size exceeds limit')
                expanded += entry.file_size
                mode = (entry.external_attr >> 16) & 0xFFFF
                kind = stat.S_IFMT(mode)
                if kind not in (0, stat.S_IFREG, stat.S_IFDIR):
                    raise ValueError('source archive contains a special file')
            bad_entry = archive.testzip()
            if bad_entry is not None:
                raise ValueError('source archive CRC failure')
    except (OSError, zipfile.BadZipFile, RuntimeError, EOFError):
        raise ValueError('source archive is malformed') from None


def validate_version(version: str) -> str:
    if not VERSION_RE.fullmatch(version) or version == 'v0.0.0':
        raise ValueError('software release version must be a nonzero stable vMAJOR.MINOR.PATCH')
    return version


def _expected_names(version: str) -> set[str]:
    validate_version(version)
    return {MANIFEST, ARCHIVE_TEMPLATE.format(version=version), NOTES_TEMPLATE.format(version=version),
            *TIMESTAMP_FILES, SUMS}


def _prepared_names(directory: Path) -> set[str]:
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('software bundle must be a real directory')
    raw = _regular(directory / MANIFEST, 65536)
    manifest = json.loads(raw.decode('utf-8'), object_pairs_hook=_unique_object)
    if not isinstance(manifest, dict) or not isinstance(manifest.get('version'), str):
        raise ValueError('invalid software release manifest')
    base = {MANIFEST, ARCHIVE_TEMPLATE.format(version=manifest['version']),
            NOTES_TEMPLATE.format(version=manifest['version'])}
    if {p.name for p in directory.iterdir()} != base:
        raise ValueError('software bundle is not in the pre-timestamp state')
    _load_manifest(directory, manifest['version'], manifest.get('source_commit'))
    return base


def build(source_root: Path, version: str, source_commit: str, notes_path: Path, output: Path) -> dict:
    names = _expected_names(version)
    if not SHA_RE.fullmatch(source_commit):
        raise ValueError('source commit must be a complete lowercase 40-digit SHA')
    root = source_root.resolve()
    if source_root.is_symlink() or not source_root.is_dir():
        raise ValueError('source root must be a real directory')
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=root, capture_output=True,
                          text=True, timeout=15, check=False)
    if head.returncode or head.stdout.strip() != source_commit:
        raise ValueError('source root HEAD does not match the requested source commit')
    rel_notes = notes_path
    if rel_notes.is_absolute() or '..' in rel_notes.parts or not rel_notes.parts:
        raise ValueError('release notes path must stay inside the source repository')
    notes_name = NOTES_TEMPLATE.format(version=version)
    if notes_name not in names:
        raise ValueError('invalid release notes asset name')
    if output.exists() or output.is_symlink():
        raise ValueError('software bundle output already exists; refusing to overwrite')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.mkdir()
    archive_name = ARCHIVE_TEMPLATE.format(version=version)
    archive_path = output / archive_name
    prefix = f'openpreprint-kit-{version}/'
    try:
        with archive_path.open('xb') as archive:
            result = subprocess.run(['git', '-c', 'core.autocrlf=false', 'archive',
                                     '--format=zip', '--prefix=' + prefix,
                                     source_commit], cwd=root, stdout=archive,
                                    stderr=subprocess.PIPE, timeout=120, check=False)
        if result.returncode:
            raise ValueError('git archive failed for the fixed source commit')
        if archive_path.stat().st_size <= 0 or archive_path.stat().st_size > MAX_ASSET:
            raise ValueError('software source archive is empty or oversized')
        _validate_source_archive(archive_path, version)
        notes_bytes = subprocess.run(['git', 'show', f'{source_commit}:{rel_notes.as_posix()}'],
                                     cwd=root, capture_output=True, timeout=15, check=False)
        if notes_bytes.returncode or not notes_bytes.stdout:
            raise ValueError('release notes are absent from the fixed source commit')
        try:
            rendered_notes = notes_bytes.stdout.decode('utf-8').replace('{{VERSION}}', version).encode('utf-8')
        except UnicodeDecodeError:
            raise ValueError('release notes must be UTF-8 text') from None
        if b'{{VERSION}}' in rendered_notes:
            raise ValueError('release notes contain an unresolved version placeholder')
        (output / notes_name).write_bytes(rendered_notes)
        manifest = {
            'schema_version': 1,
            'format': 'openpreprint-kit-software-source-1',
            'version': version,
            'source_commit': source_commit,
            'archive': {'name': archive_name, 'sha256': digest_file(archive_path),
                        'size_bytes': archive_path.stat().st_size},
            'release_notes': {'name': notes_name, 'sha256': digest_file(output / notes_name),
                              'size_bytes': (output / notes_name).stat().st_size},
        }
        (output / MANIFEST).write_text(json.dumps(manifest, sort_keys=True, indent=2) + '\n', encoding='utf-8')
    except BaseException:
        for path in output.iterdir():
            if path.is_file() and not path.is_symlink():
                path.unlink()
        output.rmdir()
        raise
    return {'status': 'BUILT', 'version': version, 'source_commit': source_commit,
            'archive': archive_name, 'archive_sha256': digest_file(archive_path),
            'manifest_sha256': digest_file(output / MANIFEST)}


def stamp(directory: Path, policy_path: Path) -> dict:
    _prepared_names(directory)
    manifest_data = _regular(directory / MANIFEST)
    policy = load_policy(policy_path)
    query = make_query_for_digest(hashlib.sha256(manifest_data).digest(), policy)
    response = post_query(policy['tsa_url'], query, policy['timeout_seconds'])
    report = verify_digest(hashlib.sha256(manifest_data).digest(), query, response, policy)
    created = []
    try:
        for name, data in (('timestamp.tsq', query), ('timestamp.tsr', response)):
            path = directory / name
            with path.open('xb') as stream:
                created.append(path)
                stream.write(data)
    except BaseException:
        for path in created:
            path.unlink(missing_ok=True)
        raise
    return report


def finalize(directory: Path, policy_path: Path, version: str | None = None,
             source_commit: str | None = None) -> dict:
    manifest, archive_name, notes_name = _load_manifest(directory, version, source_commit)
    expected_before_sums = {MANIFEST, archive_name, notes_name, *TIMESTAMP_FILES}
    if {p.name for p in directory.iterdir()} != expected_before_sums:
        raise ValueError('software bundle is not ready for checksum finalization')
    policy = load_policy(policy_path)
    manifest_data = _regular(directory / MANIFEST, 65536)
    query = _regular(directory / 'timestamp.tsq', 1024 * 1024)
    response = _regular(directory / 'timestamp.tsr', 1024 * 1024)
    stamp_report = verify_digest(hashlib.sha256(manifest_data).digest(), query, response, policy)
    names = sorted(expected_before_sums)
    contents = ''.join(f'{digest_file(directory / name)}  {name}\n' for name in names)
    with (directory / SUMS).open('x', encoding='ascii', newline='') as stream:
        stream.write(contents)
    return {'status': 'FINALIZED', 'version': manifest['version'],
            'source_commit': manifest['source_commit'], 'manifest_sha256': digest_file(directory / MANIFEST),
            'archive_sha256': manifest['archive']['sha256'], 'timestamp_status': stamp_report['status'],
            'assets_checksummed': len(names)}


def _load_manifest(directory: Path, version: str | None, source_commit: str | None) -> tuple[dict, str, str]:
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('software release bundle must be a real directory')
    raw = _regular(directory / MANIFEST, 65536)
    manifest = json.loads(raw.decode('utf-8'), object_pairs_hook=_unique_object)
    if (not isinstance(manifest, dict)
            or set(manifest) != {'schema_version', 'format', 'version', 'source_commit', 'archive', 'release_notes'}
            or type(manifest.get('schema_version')) is not int or manifest['schema_version'] != 1
            or manifest.get('format') != 'openpreprint-kit-software-source-1'
            or not isinstance(manifest.get('version'), str)
            or not VERSION_RE.fullmatch(manifest['version']) or manifest['version'] == 'v0.0.0'
            or not isinstance(manifest.get('source_commit'), str)
            or not SHA_RE.fullmatch(manifest['source_commit'])):
        raise ValueError('invalid software release manifest')
    if version is not None and manifest['version'] != version:
        raise ValueError('software manifest version mismatch')
    if source_commit is not None and manifest['source_commit'] != source_commit:
        raise ValueError('software manifest source commit mismatch')
    archive_name = ARCHIVE_TEMPLATE.format(version=manifest['version'])
    notes_name = NOTES_TEMPLATE.format(version=manifest['version'])
    archive, notes = manifest['archive'], manifest['release_notes']
    for item, name in ((archive, archive_name), (notes, notes_name)):
        if (not isinstance(item, dict) or set(item) != {'name', 'sha256', 'size_bytes'}
                or item.get('name') != name or not isinstance(item.get('sha256'), str)
                or not HEX_RE.fullmatch(item['sha256']) or type(item.get('size_bytes')) is not int
                or item['size_bytes'] < 1 or item['size_bytes'] > MAX_ASSET):
            raise ValueError('invalid software release asset declaration')
        actual = _regular(directory / name)
        if len(actual) != item['size_bytes'] or digest_bytes(actual) != item['sha256']:
            raise ValueError('software release asset hash or size mismatch: ' + name)
        if name == archive_name:
            _validate_source_archive(directory / name, manifest['version'])
    return manifest, archive_name, notes_name


def verify(directory: Path, policy_path: Path, version: str | None = None,
           source_commit: str | None = None) -> dict:
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('software release bundle must be a real directory')
    manifest, archive_name, notes_name = _load_manifest(directory, version, source_commit)
    allowed = {MANIFEST, archive_name, notes_name, *TIMESTAMP_FILES, SUMS}
    actual_names = {p.name for p in directory.iterdir()}
    if actual_names != allowed:
        raise ValueError('unexpected or missing software release assets')
    sums_data = _regular(directory / SUMS, 65536).decode('ascii')
    hash_names = sorted(allowed - {SUMS})
    expected_sums = ''.join(f'{digest_file(directory / name)}  {name}\n' for name in hash_names)
    if sums_data != expected_sums:
        raise ValueError('SHA256SUMS does not match software release assets')
    query = _regular(directory / 'timestamp.tsq', 1024 * 1024)
    response = _regular(directory / 'timestamp.tsr', 1024 * 1024)
    policy = load_policy(policy_path)
    manifest_data = _regular(directory / MANIFEST, 65536)
    timestamp_report = verify_digest(hashlib.sha256(manifest_data).digest(), query, response, policy)
    return {'status': 'PASS', 'version': manifest['version'], 'source_commit': manifest['source_commit'],
            'manifest_sha256': digest_file(directory / MANIFEST),
            'archive_sha256': manifest['archive']['sha256'], 'asset_count': len(allowed),
            'timestamp': timestamp_report}


class _NoApiRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, file_pointer, code, message, headers, new_url):
        raise ValueError('GitHub API redirect refused; publication state requires inspection')


def _api_json(repository: str, path: str, token: str) -> dict:
    import urllib.error
    import urllib.request
    request = urllib.request.Request('https://api.github.com/repos/' + repository + path,
        headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/vnd.github+json',
                 'X-GitHub-Api-Version': '2026-03-10', 'User-Agent': 'OpenPreprint-Kit-software-release-verify'})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoApiRedirect())
    try:
        response = opener.open(request, timeout=30)
    except urllib.error.HTTPError as exc:
        response = exc
    except (urllib.error.URLError, TimeoutError):
        raise ValueError('GitHub release readback unavailable; publication state requires inspection') from None
    with response:
        if response.status != 200:
            raise ValueError('GitHub release readback failed; publication state requires inspection')
        raw = response.read(2 * 1024 * 1024 + 1)
    if len(raw) > 2 * 1024 * 1024:
        raise ValueError('GitHub release metadata is oversized')
    value = json.loads(raw.decode('utf-8'), object_pairs_hook=_unique_object)
    if not isinstance(value, dict):
        raise ValueError('GitHub release metadata is invalid')
    return value


def _public_asset_url(url: object) -> str:
    if not isinstance(url, str):
        raise ValueError('invalid public Release asset URL')
    parsed_url = urlsplit(url)
    try:
        valid_port = parsed_url.port in (None, 443)
    except ValueError:
        valid_port = False
    if (parsed_url.scheme != 'https' or parsed_url.hostname != 'github.com'
            or parsed_url.username is not None or parsed_url.password is not None
            or not valid_port or not parsed_url.path.startswith('/')
            or parsed_url.query or parsed_url.fragment):
        raise ValueError('invalid public Release asset URL')
    return url


def verify_public(directory: Path, repository: str, version: str, source_commit: str,
                  token: str, policy_path: Path) -> dict:
    import urllib.request
    if not REPO_RE.fullmatch(repository) or not token or any(c.isspace() for c in token):
        raise ValueError('a canonical repository and GitHub read token are required')
    local = verify(directory, policy_path, version, source_commit)
    release = _api_json(repository, '/releases/tags/' + version, token)
    if release.get('draft') is not False or release.get('immutable') is not True:
        raise ValueError('published Release is not confirmed public and immutable')
    ref = _api_json(repository, '/git/ref/tags/' + version, token)
    obj = ref.get('object')
    while isinstance(obj, dict) and obj.get('type') == 'tag':
        tag = _api_json(repository, '/git/tags/' + str(obj.get('sha', '')), token)
        obj = tag.get('object')
    if not isinstance(obj, dict) or obj.get('type') != 'commit' or obj.get('sha') != source_commit:
        raise ValueError('published tag does not resolve to the verified source commit')
    local_names = sorted(p.name for p in directory.iterdir())
    assets = release.get('assets')
    if not isinstance(assets, list) or sorted(a.get('name') for a in assets if isinstance(a, dict)) != local_names:
        raise ValueError('published Release asset inventory differs from the verified bundle')
    readbacks = []
    for asset in assets:
        name = asset['name']
        expected_digest = 'sha256:' + digest_file(directory / name)
        if asset.get('digest') != expected_digest:
            raise ValueError('published asset digest metadata mismatch: ' + name)
        url = asset.get('browser_download_url')
        url = _public_asset_url(url)
        request = urllib.request.Request(url, headers={'User-Agent': 'OpenPreprint-Kit-anonymous-verification'})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read(MAX_ASSET + 1)
        actual = digest_bytes(data)
        if len(data) > MAX_ASSET or actual != expected_digest.removeprefix('sha256:'):
            raise ValueError('anonymous Release asset byte mismatch: ' + name)
        readbacks.append({'name': name, 'size_bytes': len(data), 'sha256': actual,
                          'anonymous_download': True})
    return {'status': 'PASS', 'release_id': release.get('id'), 'tag': version,
            'source_commit': source_commit, 'immutable': True, 'asset_count': len(readbacks),
            'assets': readbacks, 'timestamp_verified': local['timestamp']['status'] == 'VERIFIED'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('build')
    p.add_argument('--source-root', type=Path, required=True)
    p.add_argument('--version', required=True)
    p.add_argument('--source-commit', required=True)
    p.add_argument('--notes-path', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p = sub.add_parser('stamp')
    p.add_argument('--directory', type=Path, required=True)
    p.add_argument('--policy', type=Path, required=True)
    p = sub.add_parser('verify')
    p.add_argument('--directory', type=Path, required=True)
    p.add_argument('--policy', type=Path, required=True)
    p.add_argument('--version')
    p.add_argument('--source-commit')
    p = sub.add_parser('finalize')
    p.add_argument('--directory', type=Path, required=True)
    p.add_argument('--policy', type=Path, required=True)
    p.add_argument('--version')
    p.add_argument('--source-commit')
    p = sub.add_parser('verify-public')
    p.add_argument('--directory', type=Path, required=True)
    p.add_argument('--policy', type=Path, required=True)
    p.add_argument('--repository', required=True)
    p.add_argument('--version', required=True)
    p.add_argument('--source-commit', required=True)
    p.add_argument('--token', default=os.environ.get('GH_TOKEN', ''))
    args = parser.parse_args()
    try:
        if args.command == 'build':
            result = build(args.source_root, args.version, args.source_commit, args.notes_path, args.out)
        elif args.command == 'stamp':
            result = stamp(args.directory, args.policy)
        elif args.command == 'verify':
            result = verify(args.directory, args.policy, args.version, args.source_commit)
        elif args.command == 'finalize':
            result = finalize(args.directory, args.policy, args.version, args.source_commit)
        else:
            result = verify_public(args.directory, args.repository, args.version,
                                   args.source_commit, args.token, args.policy)
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0
    except (OSError, ValueError, TypeError, KeyError, UnicodeError,
            json.JSONDecodeError, subprocess.SubprocessError) as exc:
        print('FAIL: software release verification: ' + str(exc)[:500], file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
