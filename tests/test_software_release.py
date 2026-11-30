from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import software_release


class SoftwareReleaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / 'source'
        self.root.mkdir()
        (self.root / 'scripts').mkdir()
        (self.root / 'scripts' / 'hello.py').write_text('print("hello")\n', encoding='utf-8')
        (self.root / 'RELEASE_NOTES_v1.0.0.md').write_text('# software release\n', encoding='utf-8')
        (self.root / 'RELEASE_NOTES_TEMPLATE.md').write_text(
            '# OpenPreprint Kit software {{VERSION}}\nVerify with `gh release verify {{VERSION}}`\n',
            encoding='utf-8')
        subprocess.run(['git', 'init', '--quiet', '-b', 'main'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.name', 'OpenPreprint Kit test'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.email', 'opk-test@example.invalid'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'core.autocrlf', 'true'], cwd=self.root, check=True)
        subprocess.run(['git', 'add', '.'], cwd=self.root, check=True)
        subprocess.run(['git', 'commit', '--quiet', '-m', 'fixture'], cwd=self.root, check=True)
        self.commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=self.root, text=True).strip()
        self.out = Path(self.tmp.name) / 'bundle'
        self.policy_path = Path(self.tmp.name) / 'policy.json'
        self.policy = {'tsa_url': 'https://tsa.example.invalid/tsr', 'policy_oid': '1.2.3.4',
                       'timeout_seconds': 10}

    def tearDown(self):
        self.tmp.cleanup()

    def build(self):
        return software_release.build(self.root, 'v1.0.0', self.commit,
                                      Path('RELEASE_NOTES_v1.0.0.md'), self.out)

    def add_mock_timestamp(self):
        (self.out / 'timestamp.tsq').write_bytes(b'synthetic request')
        (self.out / 'timestamp.tsr').write_bytes(b'synthetic response')

    def test_build_is_bound_to_the_complete_source_commit(self):
        report = self.build()
        self.assertEqual(report['source_commit'], self.commit)
        archive = self.out / 'openpreprint-kit-v1.0.0-source.zip'
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(), report['archive_sha256'])
        with zipfile.ZipFile(archive) as bundle:
            names = bundle.namelist()
            archived_notes = bundle.read('openpreprint-kit-v1.0.0/RELEASE_NOTES_v1.0.0.md')
        released_notes = (self.out / 'RELEASE_NOTES_v1.0.0.md').read_bytes()
        self.assertEqual(archived_notes, released_notes)
        self.assertIn('openpreprint-kit-v1.0.0/scripts/hello.py', names)
        self.assertIn('openpreprint-kit-v1.0.0/RELEASE_NOTES_v1.0.0.md', names)
        self.assertEqual(set(p.name for p in self.out.iterdir()),
                         {software_release.MANIFEST, 'openpreprint-kit-v1.0.0-source.zip',
                          'RELEASE_NOTES_v1.0.0.md'})

    def test_build_rejects_a_source_sha_other_than_checkout_head(self):
        with self.assertRaisesRegex(ValueError, 'does not match'):
            software_release.build(self.root, 'v1.0.0', '0' * 40,
                                   Path('RELEASE_NOTES_v1.0.0.md'), self.out)
        self.assertFalse(self.out.exists())

    def test_build_renders_new_semver_into_versioned_release_notes(self):
        output = Path(self.tmp.name) / 'new-version-bundle'
        report = software_release.build(self.root, 'v1.0.1', self.commit,
                                        Path('RELEASE_NOTES_TEMPLATE.md'), output)
        notes = (output / 'RELEASE_NOTES_v1.0.1.md').read_text(encoding='utf-8')
        self.assertEqual(report['version'], 'v1.0.1')
        self.assertIn('# OpenPreprint Kit software v1.0.1', notes)
        self.assertIn('gh release verify v1.0.1', notes)
        self.assertNotIn('{{VERSION}}', notes)
        manifest = json.loads((output / software_release.MANIFEST).read_text(encoding='utf-8'))
        self.assertEqual(manifest['release_notes']['sha256'],
                         hashlib.sha256(notes.encode('utf-8')).hexdigest())

    def test_release_version_is_stable_semver_only(self):
        for version in ('v0.1.0', 'v1.0.1', 'v12.34.56'):
            with self.subTest(version=version):
                self.assertEqual(software_release.validate_version(version), version)
        for version in ('v0.0.0', '1.0.0', 'v1.0', 'v01.0.0', 'v1.0.0-rc.1', 'v1.0.0;echo bad'):
            with self.subTest(version=version):
                with self.assertRaisesRegex(ValueError, 'nonzero stable'):
                    software_release.validate_version(version)

    def test_build_refuses_to_overwrite_existing_bundle(self):
        self.build()
        with self.assertRaisesRegex(ValueError, 'refusing to overwrite'):
            software_release.build(self.root, 'v1.0.0', self.commit,
                                   Path('RELEASE_NOTES_v1.0.0.md'), self.out)

    def test_source_archive_rejects_path_traversal_and_special_files(self):
        unsafe = Path(self.tmp.name) / 'unsafe.zip'
        with zipfile.ZipFile(unsafe, 'w') as archive:
            archive.writestr('openpreprint-kit-v1.0.0/../outside.txt', 'bad')
        with self.assertRaisesRegex(ValueError, 'unsafe or duplicate path'):
            software_release._validate_source_archive(unsafe, 'v1.0.0')

        for member in ('openpreprint-kit-v1.0.0/.. /outside.txt',
                       'openpreprint-kit-v1.0.0/dir./outside.txt',
                       'openpreprint-kit-v1.0.0/dir/file:stream',
                       'openpreprint-kit-v1.0.0/CON.txt'):
            with self.subTest(member=member):
                with zipfile.ZipFile(unsafe, 'w') as archive:
                    archive.writestr(member, 'bad')
                with self.assertRaisesRegex(ValueError, 'unsafe or duplicate path'):
                    software_release._validate_source_archive(unsafe, 'v1.0.0')

        collision_sets = (
            ('openpreprint-kit-v1.0.0/Module.py', 'openpreprint-kit-v1.0.0/module.py'),
            ('openpreprint-kit-v1.0.0/Dir/one.txt', 'openpreprint-kit-v1.0.0/dir/two.txt'),
            ('openpreprint-kit-v1.0.0/caf\u00e9.txt', 'openpreprint-kit-v1.0.0/cafe\u0301.txt'),
            ('openpreprint-kit-v1.0.0/folder', 'openpreprint-kit-v1.0.0/folder/child.txt'),
        )
        for members in collision_sets:
            with self.subTest(members=members):
                with zipfile.ZipFile(unsafe, 'w') as archive:
                    for member in members:
                        archive.writestr(member, 'content')
                with self.assertRaisesRegex(ValueError, 'unsafe or duplicate path'):
                    software_release._validate_source_archive(unsafe, 'v1.0.0')

        with zipfile.ZipFile(unsafe, 'w') as archive:
            info = zipfile.ZipInfo('openpreprint-kit-v1.0.0/secret')
            info.create_system = 3
            info.external_attr = (0o120777 << 16)
            archive.writestr(info, 'target')
        with self.assertRaisesRegex(ValueError, 'special file'):
            software_release._validate_source_archive(unsafe, 'v1.0.0')

    def test_source_archive_requires_expected_root_and_valid_crc(self):
        unsafe = Path(self.tmp.name) / 'unsafe.zip'
        with zipfile.ZipFile(unsafe, 'w') as archive:
            archive.writestr('other-project/source.py', 'content')
        with self.assertRaisesRegex(ValueError, 'unsafe or duplicate path'):
            software_release._validate_source_archive(unsafe, 'v1.0.0')

        self.build()
        archive_path = self.out / 'openpreprint-kit-v1.0.0-source.zip'
        with zipfile.ZipFile(archive_path) as source:
            info = source.getinfo('openpreprint-kit-v1.0.0/scripts/hello.py')
            data_offset = info.header_offset + 30 + len(info.filename.encode()) + len(info.extra)
        corrupted = bytearray(archive_path.read_bytes())
        corrupted[data_offset] ^= 0xFF
        unsafe.write_bytes(corrupted)
        with self.assertRaisesRegex(ValueError, 'CRC'):
            software_release._validate_source_archive(unsafe, 'v1.0.0')

    def test_public_asset_url_rejects_lookalike_hosts(self):
        for url in ('https://github.com.evil.example/file',
                    'https://user@github.com/file', 'http://github.com/file',
                    'https://github.com/file?token=secret'):
            with self.assertRaisesRegex(ValueError, 'invalid public Release asset URL'):
                software_release._public_asset_url(url)
        self.assertEqual(software_release._public_asset_url('https://github.com/owner/repo/releases/download/v1/a.zip'),
                         'https://github.com/owner/repo/releases/download/v1/a.zip')

    def test_authenticated_github_api_client_disables_proxies_and_redirects(self):
        with patch('software_release.urllib.request.build_opener') as build_opener:
            build_opener.return_value.open.side_effect = ValueError('redirect refused')
            with self.assertRaisesRegex(ValueError, 'redirect refused'):
                software_release._api_json('owner/repo', '/releases/tags/v1.0.0', 'test-token')

        handlers = build_opener.call_args.args
        self.assertIsInstance(handlers[0], software_release.urllib.request.ProxyHandler)
        self.assertEqual(handlers[0].proxies, {})
        self.assertIsInstance(handlers[1], software_release._NoApiRedirect)

    def test_software_release_workflow_is_gated_and_least_privilege(self):
        workflow_path = ROOT / '.github' / 'workflows' / 'software-release.yml'
        workflow = yaml.load(workflow_path.read_text(encoding='utf-8'), Loader=yaml.BaseLoader)
        self.assertEqual(set(workflow['on']), {'workflow_dispatch'})
        self.assertEqual(workflow['on']['workflow_dispatch']['inputs']['publish']['default'], 'false')
        self.assertEqual(workflow['on']['workflow_dispatch']['inputs']['release_version']['type'], 'string')
        self.assertTrue(workflow['on']['workflow_dispatch']['inputs']['release_version']['required'])
        self.assertEqual(workflow['jobs']['build-candidate']['env']['VERSION'], '${{ inputs.release_version }}')
        self.assertEqual(workflow['jobs']['fresh-offline-verify']['env']['VERSION'],
                         '${{ inputs.release_version }}')
        self.assertEqual(workflow['jobs']['publish']['env']['VERSION'], '${{ inputs.release_version }}')
        candidate_steps = workflow['jobs']['build-candidate']['steps']
        validation_index = next(i for i, step in enumerate(candidate_steps)
                                if step.get('name') == 'Validate the requested stable SemVer before release operations')
        dependency_index = next(i for i, step in enumerate(candidate_steps)
                                if step.get('name') == 'Install hash-locked dependencies')
        self.assertGreater(validation_index, dependency_index)
        self.assertEqual(workflow['permissions'], {'contents':'read','checks':'read'})
        self.assertEqual(workflow['jobs']['build-candidate']['permissions'],
                         {'contents':'read','checks':'read'})
        self.assertEqual(workflow['jobs']['publish']['permissions'],
                         {'contents':'write','actions':'read'})
        self.assertEqual(workflow['jobs']['publish']['if'], 'inputs.publish == true')
        candidate_steps = workflow['jobs']['build-candidate']['steps']
        test_step = next(step for step in candidate_steps if step.get('name') == 'Run complete test suite')
        self.assertEqual(test_step['shell'], 'bash')
        self.assertIn('set -euo pipefail', test_step['run'])
        self.assertIn('python -m unittest discover -s tests -v 2>&1 | tee', test_step['run'])
        check_step = next(step for step in candidate_steps if step.get('name') ==
                          'Require all mandatory CI checks on this exact main SHA')
        preflight_step = next(step for step in candidate_steps if step.get('name') ==
                              'Confirm unused version preconditions without changing repository settings')
        self.assertEqual(check_step['env']['GH_TOKEN'], '${{ github.token }}')
        self.assertEqual(preflight_step['env']['GH_TOKEN'], '${{ secrets.OPK_ADMIN_READ_TOKEN }}')
        check_script = check_step['run']
        self.assertIn('latest=max(matching', check_script)
        self.assertIn('--paginate --slurp', check_script)
        self.assertIn("page['total_count']", check_script)
        self.assertIn("sum(len(page['check_runs']) for page in pages)", check_script)
        self.assertIn('GitHub Actions token is unavailable', check_script)
        for context in ('windows-regression (3.10)','windows-regression (3.12)',
                        'macos-regression (3.10)','macos-regression (3.12)'):
            self.assertIn(context, check_script)

    def test_publishing_waits_for_offline_verify_and_anonymous_readback(self):
        workflow_text = (ROOT / '.github' / 'workflows' / 'software-release.yml').read_text(encoding='utf-8')
        workflow = yaml.load(workflow_text, Loader=yaml.BaseLoader)
        jobs = workflow['jobs']
        self.assertEqual(jobs['fresh-offline-verify']['needs'], 'build-candidate')
        offline = next(step for step in jobs['fresh-offline-verify']['steps'] if step.get('name') ==
                       'Restore and verify with network proxies disabled')['run']
        self.assertIn('unset HTTP_PROXY HTTPS_PROXY ALL_PROXY', offline)
        self.assertIn('software_release.py verify', offline)
        self.assertIn("assert (root/'RELEASE_NOTES_TEMPLATE.md').is_file()", offline)
        self.assertNotIn("root/f'RELEASE_NOTES_{version}.md'", offline)
        publish = next(step for step in jobs['publish']['steps'] if step.get('name') ==
                       'Create draft and compare exact release assets')['run']
        make_public = next(step for step in jobs['publish']['steps'] if step.get('name') ==
                           'Publish the verified draft as an immutable Release')['run']
        publish_verify_step = next(step for step in jobs['publish']['steps'] if step.get('name') ==
                                   'Publish the verified draft as an immutable Release')
        readback = next(step for step in jobs['publish']['steps'] if step.get('name') ==
                        'Verify public metadata and anonymously download every asset')['run']
        self.assertEqual(publish_verify_step['shell'], 'bash')
        self.assertIn('git/refs', publish)
        self.assertIn('ref=refs/tags/$VERSION', publish)
        self.assertIn('gh release create "$VERSION"', publish)
        self.assertIn('--verify-tag', publish)
        self.assertNotIn('--target', publish)
        self.assertLess(publish.index('git/refs'), publish.index('gh release create'))
        self.assertIn('--verify-tag', publish[publish.index('python scripts/software_release.py verify'):])
        self.assertLess(make_public.index('--verify-tag'),
                        make_public.index('gh release edit "$VERSION" --draft=false'))
        self.assertLess(make_public.index('gh release edit "$VERSION" --draft=false'),
                        make_public.index('gh release verify "$VERSION"'))
        self.assertIn('for delay in 0 2 5 10 20', make_public)
        self.assertIn('Release attestation is not available yet', make_public)
        self.assertIn('preserve it and inspect verification manually', make_public)
        self.assertIn('software_release.py verify-public', readback)
        self.assertNotIn('v1.0.0', workflow_text)

    def test_timestamp_and_sums_bind_the_bundle_and_detect_asset_changes(self):
        self.build()
        manifest_digest = hashlib.sha256((self.out / software_release.MANIFEST).read_bytes()).digest()
        with patch('software_release.load_policy', return_value=self.policy), \
                patch('software_release.make_query_for_digest', return_value=b'query') as make_query, \
                patch('software_release.post_query', return_value=b'response') as post_query, \
                patch('software_release.verify_digest', return_value={'status': 'VERIFIED'}):
            result = software_release.stamp(self.out, self.policy_path)
            self.assertEqual(result['status'], 'VERIFIED')
            make_query.assert_called_once_with(manifest_digest, self.policy)
            post_query.assert_called_once()
            finalized = software_release.finalize(self.out, self.policy_path, 'v1.0.0', self.commit)
            self.assertEqual(finalized['status'], 'FINALIZED')
            verified = software_release.verify(self.out, self.policy_path, 'v1.0.0', self.commit)
        self.assertEqual(verified['status'], 'PASS')
        (self.out / 'openpreprint-kit-v1.0.0-source.zip').write_bytes(b'tampered')
        with patch('software_release.load_policy', return_value=self.policy), \
                patch('software_release.verify_digest', return_value={'status': 'VERIFIED'}):
            with self.assertRaisesRegex(ValueError, 'hash or size mismatch'):
                software_release.verify(self.out, self.policy_path, 'v1.0.0', self.commit)

    def test_timestamp_refuses_existing_sidecars(self):
        self.build()
        (self.out / 'timestamp.tsq').write_bytes(b'existing')
        with self.assertRaisesRegex(ValueError, 'pre-timestamp state'):
            software_release.stamp(self.out, self.policy_path)

    def test_duplicate_manifest_keys_are_rejected(self):
        self.build()
        path = self.out / software_release.MANIFEST
        path.write_text('{"schema_version":1,"schema_version":1}', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'duplicate JSON key'):
            software_release._prepared_names(self.out)


if __name__ == '__main__':
    unittest.main()
