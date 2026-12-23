from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Community(unittest.TestCase):
    def test_channels(self):
        for name in ('CODE_OF_CONDUCT.md','ACCESSIBILITY.md'):
            text=(ROOT/name).read_text(encoding='utf-8')
            self.assertIn('SECURITY.md',text)
            self.assertIn(name,(ROOT/'CONTRIBUTING.md').read_text(encoding='utf-8'))

    def test_forms(self):
        forms=list((ROOT/'.github/ISSUE_TEMPLATE').glob('*.yml'))
        self.assertEqual(len(forms),6)
        for path in forms:
            text=path.read_text(encoding='utf-8')
            for marker in ('NB-DEMO','type: dropdown','type: textarea','Other / Diğer','type: checkboxes'):
                self.assertIn(marker,text)

    def test_release_draft(self):
        text=(ROOT/'.github/workflows/release.yml').read_text(encoding='utf-8')
        for marker in ('workflow_dispatch','--draft','--verify-tag','MB-Universal.txt','MB-Quick.txt','git archive'):
            self.assertIn(marker,text)
        self.assertNotIn('--clobber',text)
