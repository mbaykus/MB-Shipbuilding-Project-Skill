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

    def test_matrix(self):
        self.assertEqual([r.band(i) for i in [4,5,10,20,None]],['Low','Moderate','High','Critical','Unrated'])
        rows=[dict(ID='R1',Probability=4,Impact=5),dict(ID='R2'),dict(ID='R3',Status='Closed')]
        result=r.matrix(rows)
        self.assertEqual(result['grid'][3][4],['R1'])
        self.assertEqual(result['unrated'],['R2'])

    def test_schedule(self):
        row=dict(Baseline='2028-02-28',Forecast='2028-03-01')
        self.assertEqual(r.schedule(row),'Forecast +2 calendar days')
        self.assertIsNone(r.schedule(dict(row,Actual='2028-03-01')))
        self.assertEqual(r.schedule({}),'Verify dates')

    def test_supply(self):
        row={'Promised arrival':'2027-03-02','Required on site':'2027-03-01'}
        self.assertIn('1 day',r.supply(row))
        row['Required on site']='2027-03-02'
        self.assertEqual(r.supply(row),'No arrival buffer')

    def test_hold(self):
        row={'Status':'Closed','Point type':'Hold','Release ref':'TBD'}
        self.assertIn('Escalate',r.technical(9,row))
        row['Release ref']='REL-123'
        self.assertIsNone(r.technical(9,row))
        self.assertTrue(r.technical(11,row))

    def test_actions(self):
        for due,expected in [('01','Today'),('08','Next 7 days'),('09','Later')]:
            result=r.actions(dict(Due='2027-05-'+due),'2027-05-01')
            self.assertEqual(result['timing'],expected)
            self.assertIn('Residual risk',result['missing'])
