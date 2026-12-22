from tools import risks as r
from tools.build_universal import ROOT
import unittest


class Risks(unittest.TestCase):
    def test_charter(self):
        root=ROOT/'templates/nb-tracker'
        self.assertEqual(r.register(root,0),[])
        with self.assertRaises(ValueError):
            r.charter(root,'NB-026')

    def test_scores(self):
        self.assertIsNone(r.score('TBD',5))
        self.assertEqual(r.score('4',5),20)
        for v in (0,6,1.5,True):
            with self.assertRaises(ValueError):
                r.score(v,4)
