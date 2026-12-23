import unittest
from datetime import date
from tools import risks, review, claims, progress, weight
from tools.build_universal import ROOT

CUT=date(2028,3,2)
PLAN=ROOT/'templates/planning'


class Consistency(unittest.TestCase):
    def test_margin(self):
        row={'ID':'PO-1','Status':'Open','Required on site':'2028-03-12',
             'Promised arrival':'2028-03-08','ETA':'2028-03-11','Inspection days':'3'}
        self.assertEqual(review.supply(row,CUT)['margin_days'],-2)
        self.assertIn('-2',risks.supply(row,CUT))
        row['ETA']='2028-03-07'
        row['Build due']='2028-03-10'
        self.assertIn('manufacturing',risks.supply(row,CUT))

    def test_pending(self):
        for marker in ('Bekleniyor','Pending','-','BEKLENİYOR','TBD'):
            out=claims.notice({'ID':'C','Notice ID':'L','Granted EOT':'5','Decision ref':marker},
                              {'L':{'Service date':'2028-02-28','Service proof':marker}},CUT)
            self.assertFalse(out['service_documented'])
            self.assertIsNone(out['decision_backed_days'])
            data=progress.read(PLAN/'Progress-Example.json')
            data['items'][0]['evidence']=marker
            with self.assertRaises(ValueError):
                progress.progress(data)

    def test_baseline(self):
        for field in ('units','hull','datum','condition'):
            data=progress.read(PLAN/'Weight-Example.json')
            data['baseline'][field]='other'
            with self.assertRaises(ValueError):
                weight.calculate(data)


class PlanningEvidence(unittest.TestCase):
    def test_dependency_and_reuse(self):
        from tools import wbs,reuse,create_sister_ship as ship
        rows=[dict(Hull='X',Code=k,Title=k,Package=k,Discipline='P',Evidence='TBD',Status='Closed') for k in 'AB']
        rows[1].update(Predecessors='A',Status='Open')
        self.assertRaises(ValueError,wbs.validate,rows,'X')
        self.assertEqual(wbs.blockers(rows,'B'),['a'])
        rows[0]['Evidence']='QC-1'
        self.assertFalse(wbs.blockers(rows,'B'))
        lesson=dict(tag='ME',check='QC',basis='Pending',approved_for_reuse=True)
        self.assertFalse(reuse.preventive_checks([lesson],['ME']))
        template=dict(name='Test',revision='1',definitions={'reports':['Weekly']})
        self.assertNotEqual(ship.plan(template,'A','C',['reports']),ship.plan(template,'B','C',['reports']))

    def test_context(self):
        for key in ('baseline','cutoff','scope'):
            data=progress.read(PLAN/'Progress-Example.json')
            data['items'][0][key]='OTHER'
            self.assertRaises(ValueError,progress.progress,data)

    def test_closure(self):
        row={'ID':'PO-1','Status':'Closed','Required on site':'2028-03-04',
             'ETA':'2028-03-06','Inspection days':'2'}
        self.assertIn('closure',risks.supply(row,CUT))
        row.update(Received='2028-03-01',Released='2028-03-02',Evidence='QC-1')
        self.assertIsNone(risks.supply(row,CUT))
        hp={'Status':'Cancelled','Point type':'HP'}
        self.assertIn('cancellation',risks.technical(9,hp))
        hp['Evidence']='Cancellation 1'
        self.assertIsNone(risks.technical(9,hp))
