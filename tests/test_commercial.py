import unittest
from tools.build_universal import ROOT, build


class Commercial(unittest.TestCase):
    def test_guide(self):
        guide=(ROOT/'COMMERCIAL.md').read_text()
        self.assertIn(guide.strip(),build())
        self.assertLess(guide.index('## English'),guide.index('## Türkçe'))
        for term in ('Training','Support','Private library','ERP integration','AGPL-3.0-only',
                     'Corresponding Source','v1.1.0','ticari alt lisans','ek lisans'):
            self.assertIn(term.casefold(),guide.casefold())
        for name in ('LICENSE','notices/MIT-v1.1.0.txt','LICENSING.md','CONTRIBUTING.md'):
            self.assertTrue((ROOT/name).is_file())

    def test_roadmap(self):
        history=(ROOT/'REV-PLAN.md').read_text()
        for i in range(19,28):
            self.assertEqual(history.count(f'| REV-{i} | v1.{i}.0 |'),1)
