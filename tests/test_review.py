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
