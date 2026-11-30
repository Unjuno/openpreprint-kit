"""Approved first paper publication: mock GitHub transport, never fake public success."""
import importlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from pdf_fixture import write_pdf
from test_pilot import FakeGitHub
import test_timestamp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
SCRIPT = ROOT / 'scripts/first_paper_publish.py'


def module():
    return importlib.import_module('first_paper_publish')


class FirstPaperPublishTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.authority_temp = tempfile.TemporaryDirectory()
        cls.base = Path(cls.authority_temp.name)
        cls.authority = test_timestamp.Authority(cls.base / 'tsa')
        cls.policy = cls.base / 'policy.json'
        cls.policy.write_text(json.dumps(cls.authority.policy()))

    @classmethod
    def tearDownClass(cls):
        cls.authority_temp.cleanup()

    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), 'approved first-paper publication entry point is missing')
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.pdf = self.root / 'paper.pdf'
        write_pdf(self.pdf)
        self.gateway = FakeGitHub(self.root)
        self.gateway.template['is_template'] = True
        self.output = self.root / 'publication'
        import hashlib
        self.fingerprint = hashlib.sha256(self.pdf.read_bytes()).hexdigest()

    def tsa(self, url, query, timeout):
        with tempfile.TemporaryDirectory() as d:
            q, r = Path(d)/'query.tsq', Path(d)/'reply.tsr'
            q.write_bytes(query)
            self.authority.sign(q, r)
            return r.read_bytes()

    def test_manuscript_tree_copy_rejects_junction_swap_before_copying_bytes(self):
        import first_paper_selftest as selftest
        root = self.root / 'manuscript'
        (root / 'data').mkdir(parents=True)
        (root / 'data' / 'public.csv').write_bytes(b'public\n')
        outside = self.root / 'outside-tree'
        outside.mkdir()
        (outside / 'secret.csv').write_bytes(b'LOCAL_PRIVATE_SENTINEL')
        destination = self.root / 'stage' / 'data'
        original_read = selftest.safe_read_bytes

        def swap_then_read(read_root, relative, max_bytes):
            data_dir = root / 'data'
            data_dir.rename(root / 'data-original')
            if os.name == 'nt':
                result = subprocess.run(['cmd', '/c', 'mklink', '/J', str(data_dir), str(outside)],
                                        capture_output=True)
                if result.returncode:
                    (root / 'data-original').rename(data_dir)
                    self.skipTest('junction creation unavailable on this host')
            else:
                data_dir.symlink_to(outside, target_is_directory=True)
            return original_read(read_root, relative, max_bytes)

        with patch.object(selftest, 'safe_read_bytes', side_effect=swap_then_read):
            with self.assertRaises((OSError, ValueError)):
                selftest.copy_manuscript_tree(root, 'data', destination)
        self.assertFalse((destination / 'secret.csv').exists())
        if destination.exists():
            self.assertNotIn(b'LOCAL_PRIVATE_SENTINEL', b''.join(
                path.read_bytes() for path in destination.rglob('*') if path.is_file()))

    def test_manuscript_tree_copy_preserves_nested_regular_files(self):
        import first_paper_selftest as selftest
        root = self.root / 'manuscript'
        (root / 'analysis' / 'nested').mkdir(parents=True)
        (root / 'analysis' / 'nested' / 'run.py').write_bytes(b'print(1)\n')
        (root / 'analysis' / '__pycache__').mkdir()
        (root / 'analysis' / '__pycache__' / 'ignored.pyc').write_bytes(b'ignored')
        destination = self.root / 'stage' / 'analysis'
        selftest.copy_manuscript_tree(root, 'analysis', destination)
        self.assertEqual((destination / 'nested' / 'run.py').read_bytes(), b'print(1)\n')
        self.assertFalse((destination / '__pycache__').exists())

    def test_first_paper_staging_rechecks_approved_metadata(self):
        publish = module()
        manuscript = self.root / 'approved-manuscript'
        for area in ('data', 'analysis'):
            (manuscript / area).mkdir(parents=True)
        (manuscript / 'preprint.yaml').write_text(
            'authors:\n- name: Unjuno\n  orcid: null\nlicense: CC-BY-4.0\nversion: v0\n',
            encoding='utf-8')
        (manuscript / 'research-assets.yaml').write_text(
            'schema_version: 1\npublic_assets: []\nrelations: []\n', encoding='utf-8')
        (manuscript / 'paper.md').write_text('# Test\n', encoding='utf-8')
        (manuscript / 'LICENSE-NOTICE.txt').write_text('Test\n', encoding='utf-8')
        source = self.root / 'staged-source'
        source.mkdir()
        with patch.object(publish, 'DEFAULT_MANUSCRIPT', manuscript):
            with self.assertRaisesRegex(ValueError, 'staged manuscript metadata'):
                publish._stage(self.pdf, source)
        staged_metadata = (source / 'preprint.yaml').read_text(encoding='utf-8')
        self.assertIn('version: v0', staged_metadata)

    def execute(self, **kwargs):
        with patch('timestamp.post_query', side_effect=self.tsa):
            return module().execute('example/kit', 'example/opk-first-paper',
                self.pdf, self.fingerprint, self.policy, self.output,
                gateway=self.gateway, **kwargs)

    def test_default_plan_has_no_network_or_side_effects(self):
        with patch('subprocess.run', side_effect=AssertionError('no subprocess allowed')):
            report = module().plan('example/kit', 'example/opk-first-paper')
        self.assertFalse(report['publication_performed'])
        self.assertEqual(report['mode'], 'PLAN_ONLY')
        self.assertEqual(report['version'], 'v1')

    def test_forbidden_destinations(self):
        for dest in ('example/kit', 'EXAMPLE/KIT', 'https://github.com/example/paper', 'bad name/paper'):
            with self.subTest(dest=dest), self.assertRaises(ValueError):
                module().plan('example/kit', dest)

    def test_existing_output_untouched(self):
        self.output.mkdir()
        (self.output/'keep').write_text('previous evidence')
        with self.assertRaises(ValueError): self.execute()
        self.assertEqual((self.output/'keep').read_text(encoding='utf-8'), 'previous evidence')
        self.assertEqual(self.gateway.calls, [])

    def test_wrong_pdf_pin_stops_before_any_network(self):
        self.fingerprint = '0'*64
        with self.assertRaisesRegex(ValueError, 'fingerprint'): self.execute()
        self.assertEqual(self.gateway.calls, [])

    def test_pdf_symlink_rejected(self):
        linked = self.root/'linked.pdf'
        try:
            linked.symlink_to(self.pdf)
        except OSError as exc:
            if os.name == 'nt' and getattr(exc, 'winerror', None) == 1314:
                self.skipTest('Windows symlink privilege unavailable')
            raise
        original_pdf, original_fingerprint = self.pdf, self.fingerprint
        self.pdf = linked
        self.fingerprint = __import__('hashlib').sha256(linked.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError, 'symlink'):
            self.execute()
        self.pdf, self.fingerprint = original_pdf, original_fingerprint
        self.assertEqual(self.gateway.calls, [])

    def test_staged_parent_swapped_before_blob_read_cannot_upload_outside_bytes(self):
        publish = module()
        source = self.root / 'source'
        staged = source / 'tree'
        staged.mkdir(parents=True)
        (staged / 'data.csv').write_text('public\n', encoding='utf-8')
        outside = self.root.parent / (self.root.name + '-outside')
        outside.mkdir()
        self.addCleanup(shutil.rmtree, outside, ignore_errors=True)
        (outside / 'data.csv').write_bytes(b'LOCAL_PRIVATE_SENTINEL')
        self.gateway.repos['example/opk-first-paper'] = {
            'full_name': 'example/opk-first-paper', 'default_branch': 'main',
            'head': 'a' * 40,
        }
        original_read = publish.safe_read_bytes

        def swap_then_read(root, rel, max_bytes):
            folder = root / 'tree'
            moved = root / 'tree-original'
            folder.rename(moved)
            if os.name == 'nt':
                result = subprocess.run(['cmd', '/c', 'mklink', '/J', str(folder), str(outside)],
                                        capture_output=True)
                if result.returncode:
                    moved.rename(folder)
                    self.skipTest('junction creation unavailable on this host')
            else:
                folder.symlink_to(outside, target_is_directory=True)
            return original_read(root, rel, max_bytes)

        with patch.object(publish, 'safe_read_bytes', side_effect=swap_then_read):
            with self.assertRaises((OSError, ValueError)):
                publish._commit_inputs(self.gateway, 'example/opk-first-paper', source,
                                       ['tree/data.csv'])
        self.assertFalse(any(call[:2] == ('POST', 'repos/example/opk-first-paper/git/blobs')
                             for call in self.gateway.calls))
        self.assertNotIn(b'LOCAL_PRIVATE_SENTINEL', b''.join(self.gateway._blobs.values()))
        shutil.rmtree(outside)

    def test_existing_repository_never_modified(self):
        self.gateway.repos['example/opk-first-paper']={'full_name':'example/opk-first-paper'}
        with self.assertRaisesRegex(ValueError, 'already exists'): self.execute()
        self.assertFalse(any(c[0] in ('PATCH','PUT','POST') for c in self.gateway.calls))

    def test_immutable_setting_failure_stops_release(self):
        self.gateway.disable_immutable=True
        with self.assertRaisesRegex(ValueError, 'immutable'): self.execute()
        self.assertEqual(self.gateway.releases, {})

    def test_success_binds_real_manuscript_data_and_source_commit(self):
        report=self.execute()
        self.assertEqual(report['status'], 'PASS')
        self.assertEqual(report['state'], 'VERIFIED_PUBLIC_PREPRINT')
        self.assertFalse(report['synthetic_only'])
        self.assertEqual(report['paper_sha256'],self.fingerprint)
        self.assertEqual(report['author_display_name'],'Unjuno')
        self.assertEqual(report['license'],'CC-BY-4.0')
        self.assertEqual(report['independent_witness'],'NOT_PERFORMED')
        self.assertEqual(report['production_readiness'],'NOT_ESTABLISHED')
        release=self.gateway.releases[('example/opk-first-paper','v1')]
        metadata=json.loads(release['assets']['preprint-metadata.json'])
        self.assertEqual(metadata['source_claim']['repository'],'example/opk-first-paper')
        self.assertEqual(metadata['source_claim']['commit'],report['source_commit'])
        self.assertEqual(metadata['authors'],[{'name':'Unjuno','orcid':None}])
        self.assertTrue(report['restore_byte_equality'])
        self.assertEqual(len(release['assets']),11)
        self.assertTrue((self.output/'first-paper.opk.zip').is_file())
        self.assertFalse(any('--prerelease' in c for c in self.gateway.calls))

    def test_corrupt_draft_never_promoted(self):
        self.gateway.corrupt_draft=True
        with self.assertRaisesRegex(ValueError,'bytes differ'): self.execute()
        self.assertTrue(self.gateway.releases[('example/opk-first-paper','v1')]['draft'])
        self.assertFalse(any(c[:3]==('gh','release','edit') for c in self.gateway.calls))

    def test_attestation_failure_preserves_public_pending_state(self):
        self.gateway.fail_attestation=True
        with self.assertRaisesRegex(ValueError,'attestation'): self.execute()
        report=json.loads((self.output/'publication-report.json').read_text(encoding='utf-8'))
        self.assertEqual(report['status'],'FAIL')
        self.assertEqual(report['state'],'PUBLIC_VERIFICATION_PENDING')
        self.assertFalse(self.gateway.releases[('example/opk-first-paper','v1')]['draft'])
        self.assertFalse(report['rollback_performed'])
        self.assertTrue((self.output/'first-paper.opk.zip').is_file())
        self.assertEqual(len(report['archive_sha256']), 64)

    def test_published_paper_proves_anonymous_source_bytes_match_versioned_bundle(self):
        report = self.execute()
        self.assertEqual(report['source_snapshot']['source_snapshot'], 'VERIFIED_PUBLIC_GIT_BYTES')
        self.assertIn('paper/paper.pdf', report['source_snapshot']['checked_paths'])
        self.assertIn('analysis/summarize_ci.py', report['source_snapshot']['checked_paths'])

    def test_wrong_public_git_source_blocks_public_promotion(self):
        self.gateway.corrupt_source = True
        with self.assertRaisesRegex(ValueError, 'paper/paper.pdf'):
            self.execute()
        # A prepublication draft is expected; the safety invariant is that
        # invalid source bytes never reach a *public* immutable Release.
        draft = self.gateway.releases[('example/opk-first-paper', 'v1')]
        self.assertTrue(draft['draft'])
        report = json.loads((self.output / 'publication-report.json').read_text(encoding='utf-8'))
        self.assertEqual(report['status'], 'FAIL')
        self.assertEqual(report['state'], 'DRAFT_CREATED')
        self.assertFalse(any(c[:3] == ('gh','release','edit') for c in self.gateway.calls))

    def test_only_declared_paper_files_are_uploaded(self):
        self.execute()
        blobs=[c for c in self.gateway.calls if c[:2]==('POST','repos/example/opk-first-paper/git/trees')]
        self.assertEqual(len(blobs),1)
        names={entry['path'] for entry in blobs[0][2]['tree']}
        self.assertIn('paper/paper.pdf',names)
        self.assertIn('data/baseline-ci.txt.gz',names)
        self.assertIn('analysis/summarize_ci.py',names)
        self.assertNotIn('timestamp-policy.json',names)
        self.assertNotIn('trust/ca.pem',names)
        self.assertFalse(any('key' in p or 'private' in p for p in names))

