"""Integration contracts across manual publishing and read-only CI."""
from pathlib import Path
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[1]
class OperationGuardTests(unittest.TestCase):
    def test_api_preflight_precedes_timestamp_and_release(self):
        text=(ROOT/'.github/workflows/publish.yml').read_text(encoding='utf-8')
        self.assertLess(text.index('scripts/preflight.py --repository'),text.index('timestamp.py stamp'))
        self.assertIn('secrets.OPK_ADMIN_READ_TOKEN',text)
        self.assertLess(text.index('--immutable-only'),text.index('--draft=false'))
    def test_preprint_release_creates_and_rechecks_exact_source_tag(self):
        doc=yaml.load((ROOT/'.github/workflows/publish.yml').read_text(encoding='utf-8'),Loader=yaml.BaseLoader)
        steps=doc['jobs']['publish']['steps']
        create=next(step['run'] for step in steps if step.get('name')=='Create draft and verify downloaded evidence')
        recheck=next(step['run'] for step in steps if step.get('name')=='Recheck exact source tag immediately before promotion')
        promotion=next(step['run'] for step in steps if step.get('name')=='Publish verified draft')
        recheck_index=next(i for i,step in enumerate(steps) if step.get('name')=='Recheck exact source tag immediately before promotion')
        promotion_index=next(i for i,step in enumerate(steps) if step.get('name')=='Publish verified draft')
        self.assertIn('git/refs',create)
        self.assertIn('--verify-tag',create)
        self.assertNotIn('--target',create)
        self.assertLess(create.index('git/refs'),create.index('gh release create "$TAG"'))
        self.assertIn('if ! gh api --method POST',create)
        self.assertIn('verifying exact existing target',create)
        self.assertIn('--verify-tag',recheck)
        self.assertLess(recheck_index,promotion_index)
        self.assertIn('gh release edit',promotion)
    def test_records_compared_with_real_base_commit(self):
        text=(ROOT/'.github/workflows/validate.yml').read_text(encoding='utf-8')
        self.assertIn('research_record.py',text)
        self.assertIn('github.event.pull_request.base.sha',text)
        self.assertIn('fetch-depth: 0',text)
        self.assertIn('--baseline',text)
    def test_all_workflow_timeouts_are_bounded(self):
        for path in (ROOT/'.github/workflows').glob('*.yml'):
            doc=yaml.load(path.read_text(encoding='utf-8'),Loader=yaml.BaseLoader)
            for job_name, job in doc['jobs'].items():
                # Only the read-only TeX self-application can exceed 15 minutes:
                # cold Ubuntu apt mirrors exceeded 15 minutes before PDF testing.
                limit = 30 if (path.name, job_name) == (
                    'first-paper-selftest.yml', 'self-application'
                ) else 15
                self.assertLessEqual(
                    int(job['timeout-minutes']), limit,
                    f'{path.name}/{job_name}: timeout exceeds {limit} min'
                )

