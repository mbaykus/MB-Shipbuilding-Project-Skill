from tools import risks as r
from tools.build_universal import ROOT
import unittest


class Risks(unittest.TestCase):
    def test_charter(self):
        root=ROOT/'templates/nb-tracker'
        self.assertEqual(r.register(root,0),[])
        with self.assertRaises(ValueError):
            r.charter(root,'NB-026')
