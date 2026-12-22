import unittest
from tools.progress import read,progress
from tools.build_universal import ROOT


class Progress(unittest.TestCase):
    def setUp(self):
        self.data=read(ROOT/'templates/planning/Progress-Example.json')
        self.row=self.data['items'][0]

    def test_weight_not_money(self):
        out=progress(self.data,True)
        self.assertEqual([out[k] for k in ('planned_pct','physical_pct','variance_pp')],[68,54,-14])
        money=out['evm']
        self.assertEqual([money[k] for k in ('PV','EV','AC','SPI','CPI')],[65000,50000,62500,0.7692,0.8])
        self.assertEqual(money['EAC_constant_CPI'],125000)
        self.assertEqual(money['VAC_constant_CPI'],-25000)
        self.assertNotIn('evm',progress(self.data))

    def test_blank_is_not_zero(self):
        del self.row['accepted']
        out=progress(self.data,True)
        self.assertEqual(out['coverage_pct'],40)
        self.assertIsNone(out['physical_pct'])
        self.assertIsNone(out['evm']['SPI'])
        self.row['accepted']=0
        del self.row['actual_cost']
        out=progress(self.data,True)
        self.assertEqual(out['physical_pct'],12)
        self.assertIsNone(out['evm']['AC'])
        self.assertIsNone(out['evm']['CPI'])

    def test_undefined_ratios(self):
        for r in self.data['items']:
            r.update(actual_cost=0,planned=0)
        cost=progress(self.data,True)['evm']
        for key in ['SPI','CPI','EAC_constant_CPI']:
            self.assertIsNone(cost[key])

    def test_reject_invalid_data(self):
        for change in [dict(weight_pct=20),dict(accepted=101),dict(planned=-1),dict(id='wp-20'),
                       dict(accepted_unit='kg'),dict(evidence='TBD'),dict(accepted_on='2027-02-01'),
                       dict(currency='USD'),dict(hull='OTHER'),dict(total=0)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                progress(dict(self.data,items=[dict(self.row,**change),self.data['items'][1]]),True)

    def test_leaf_scope(self):
        wbs=[dict(Hull='NB-DEMO',Code='B',Title='Area',Package='HEADER',Discipline='Steel')]
        for code in ('WP-10','WP-20'):
            wbs.append(dict(wbs[0],Code=code,Parent='B',Package=code))
        self.assertEqual(progress(self.data,wbs=wbs)['physical_pct'],54)
        with self.assertRaises(ValueError):
            progress(self.data,wbs=wbs[:-1])
