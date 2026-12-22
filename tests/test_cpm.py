import unittest
from tools.cpm import read,calculate,scenario
from tools.build_universal import ROOT


class CPM(unittest.TestCase):
    def setUp(self):
        self.data=read(ROOT/'templates/planning/Schedule-Example.json')
        self.items=self.data['items']

    def test_float_and_dates(self):
        out=calculate(self.data)
        self.assertEqual(out['workdays'],8)
        self.assertEqual(out['finish'],'2027-01-21')
        self.assertEqual(out['critical'],['WP-10','WP-30','WP-40','MS-01'])
        rows={r['id']:r for r in out['activities']}
        self.assertEqual(rows['WP-20']['free_float'],2)
        self.assertEqual(rows['WP-20']['total_float'],2)
        self.assertEqual(rows['MS-01']['early_start'],out['finish'])
        self.assertEqual(rows['WP-10']['early_finish'],'2027-01-18')

    def test_delays(self):
        tie=scenario(self.data,{'WP-20':2})
        self.assertEqual(tie['impact_workdays'],0)
        self.assertIn('WP-20',tie['scenario']['critical'])
        self.assertIn(['WP-20','WP-30'],tie['scenario']['driving_links'])
        late=scenario(self.data,{'WP-20':4})
        self.assertEqual((late['impact_workdays'],late['impact_calendar_days']),(2,4))
        self.assertEqual(late['scenario']['deadline_variance_calendar_days'],4)
        self.assertEqual(self.items[1]['duration'],3)

    def test_links(self):
        for kind,start in [('FS',6),('SS',1),('FF',3),('SF',0)]:
            self.items[1]['predecessors']=[dict(id='WP-10',type=kind,lag=1)]
            self.assertEqual(calculate(self.data)['activities'][1]['ES'],start)

    def test_invalid(self):
        for patch in [dict(duration=-1),dict(duration=1.5),dict(predecessors=None),
                      dict(predecessors=[dict(id='MS-01')]),dict(predecessors=[dict(id='?')]),
                      dict(predecessors=[dict(id='WP-20',type='bad')])]:
            with self.assertRaises(ValueError):
                calculate(dict(self.data,items=[dict(self.items[0],**patch)]+self.items[1:]))
        for days in ([],[0],[8]):
            with self.assertRaises(ValueError):
                calculate(dict(self.data,weekdays=days))

    def test_wbs_logic(self):
        rows=[dict(Hull='NB-DEMO',Code=r['id'],Package=r['id'],Title=r['title'],Discipline='QA',
                   Predecessors=','.join(p['id'] for p in r['predecessors'])) for r in self.items]
        self.assertEqual(calculate(self.data,wbs=rows)['workdays'],8)
        rows[-1]['Predecessors']=''
        with self.assertRaises(ValueError):
            calculate(self.data,wbs=rows)
