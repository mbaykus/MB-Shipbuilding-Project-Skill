from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.review import rules, screen
from tools.build_universal import ROOT

CUT = date(2027,1,8)


class Rules(unittest.TestCase):
    def setUp(self):
        self.row = {'ID':'TQ-01','Authority':'DEMO','Rule or spec and edition':'Demo 2',
                    'Trigger':'keel','Effective':'2027-01-01','Threshold':'2026-05-01',
                    'Event date':'2026-05-01','Applicability':'Applies','Written ref':'D1',
                    'Evidence':'DEMO 2 ` 1','Disposition':'DEMO reply'}

    def test_boundary(self):
        self.assertEqual(rules(self.row,CUT)['review'],[])
        self.row['Effective']='2028-01-01'
        result=rules(self.row,CUT)
        self.assertFalse(result['in_force_by_cutoff'])
        self.assertTrue(result['event_at_or_after_threshold'])

    def test_exclusion(self):
        self.row['Applicability']='Excluded'
        self.assertTrue(rules(self.row,CUT)['review'])
        self.row['Trigger']='compound'
        self.assertIsNone(rules(self.row,CUT)['event_at_or_after_threshold'])

    def test_missing(self):
        out=rules({'ID':'TQ-02','Status':'Closed'},CUT)
        self.assertIn('Written ref',out['missing'])
        self.assertIn('closure',out['review'][-1])
        with self.assertRaises(ValueError):
            rules(dict(self.row,Effective='2026-02-30'),CUT)

    def test_tracker(self):
        with TemporaryDirectory() as folder:
            root=Path(folder)
            for num in ['00','03']:
                src=next((ROOT/'templates/nb-tracker').glob(num+'-*.md'))
                doc=src.read_text()
                if num=='00':
                    import re
                    doc=re.sub(r'\| Hull ID and yard \|[^|]*\|','| Hull ID and yard | NB-DEMO |',doc)
                else:
                    lines=doc.splitlines()
                    i=next(i for i,line in enumerate(lines) if line.startswith('| ID |'))
                    fields=lines[i].strip('|').split('|')
                    lines[i+2]='|'+'|'.join(self.row.get(k.strip(),'') for k in fields)+'|'
                    doc='\n'.join(lines)
                (root/src.name).write_text(doc)
            self.assertEqual(screen(root,'NB-DEMO',CUT,'rules')['rows'][0]['review'],[])
            with self.assertRaises(ValueError):
                screen(root,'NB-OTHER',CUT,'rules')


class Supply(unittest.TestCase):
    def setUp(self):
        from tools.review import supply
        self.run_row=lambda: supply(self.row,CUT)
        self.row={'ID':'PO-01','Promised arrival':'2027-01-10','ETA':'2027-01-12',
                  'Required on site':'2027-01-13','Inspection days':'3','Long lead':'Yes'}

    def test_installation(self):
        out=self.run_row()
        self.assertEqual(out['margin_days'],-2)
        self.assertEqual(out['arrival_slip_days'],2)
        self.assertEqual(out['ready_basis'],'estimate')

    def test_release(self):
        self.row.update(Received='2027-01-06',Released='2027-01-08')
        out=self.run_row()
        self.assertEqual(out['margin_days'],5)
        self.assertEqual(out['arrival_basis'],'Received')
        self.assertIn('FAT record',out['missing'])

    def test_old_tracker(self):
        del self.row['Inspection days']
        self.assertIsNone(self.run_row()['margin_days'])
        self.row['Inspection days']='0'
        self.assertEqual(self.run_row()['margin_days'],1)
        self.row['Inspection days']='-1'
        with self.assertRaises(ValueError):
            self.run_row()

    def test_sequence(self):
        self.row.update(Shipped='2027-01-06',Received='2027-01-05')
        with self.assertRaises(ValueError):
            self.run_row()
        self.row['Received']='2027-01-09'
        with self.assertRaises(ValueError):
            self.run_row()

    def test_stale(self):
        self.row.update(ETA='2026-12-31',Shipped='2027-01-01')
        self.row['Build due']='2026-12-15'
        self.assertGreaterEqual(len(self.run_row()['review']),4)
