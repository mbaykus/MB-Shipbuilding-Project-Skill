from datetime import date
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from tools.build_universal import ROOT
from tools.completion import review


class Tracker(unittest.TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.data={}
        self.mode='spaces'
        self.key='TK-01'

    def add(self,num,key,**values):
        row={'ID':key,'Evidence':'Demo signed','Status':'Closed','Updated':'2028-03-01',**values}
        self.data.setdefault(num,[]).append(row)
        return row

    def run_check(self,*keys,hull='DEMO'):
        for num in [0,*range(5,12)]:
            src=next((ROOT/'templates/nb-tracker').glob(f'{num:02}-*.md'))
            text=re.sub(r'\| Hull ID and yard \|[^|]*\|','| Hull ID and yard | DEMO |',src.read_text())
            lines=text.splitlines()
            if num in self.data:
                i=next(i for i,x in enumerate(lines) if x.startswith('| ID |'))
                fields=[k.strip() for k in lines[i].strip('|').split('|')]
                lines[i+2:i+3]=['|'+'|'.join(r.get(k,'') for k in fields)+'|' for r in self.data[num]]
            (self.root/src.name).write_text('\n'.join(lines))
        return review(self.root,hull,date(2028,3,2),self.mode,keys or [self.key])['reviews']


class Spaces(Tracker):
    def setUp(self):
        super().setUp()
        self.step=self.add(9,'I1',**{'Space ID':self.key,'Space type':'Tank','Permit state':'Issued',
                      'Closure permit':'P1','Related IDs':'W1, C1','Plan rev and step':'A 1',
                      'Result':'Pass','Release ref':'R1'})
        self.add(5,'W1',**{'Report and result':'R1 pass'})
        self.coat=self.add(7,'C1',**{'Spec and result':'S1 pass'})

    def test_multiple(self):
        a,b=self.run_check(self.key,'B12',self.key)
        self.assertEqual(a['closed_with_fields'],2)
        self.assertFalse(a['attention_ids'] or a['issues'])
        self.assertTrue(b['issues'])

    def test_reopen(self):
        self.step['Permit state']='Reopened'
        self.coat['Evidence']='TBD'
        self.step['Release ref']=''
        out=self.run_check()[0]
        self.assertEqual(out['attention_ids'],['C1','I1'])
        self.assertTrue(out['issues'])

    def test_reverse_punch(self):
        self.add(11,'N1',Status='Open',**{'Related IDs':'W1'})
        self.add(11,'N2',Location='TK-010')
        self.assertEqual(self.run_check()[0]['attention_ids'],['N1'])

    def test_boundary(self):
        self.coat['Updated']='2028-03-03'
        self.step['Related IDs']='C1; X1'
        self.assertEqual(self.run_check()[0]['attention_ids'],['C1','X1'])
        with self.assertRaises(ValueError):
            self.run_check(hull='OTHER')

    def test_duplicate(self):
        self.add(8,'W1')
        with self.assertRaises(ValueError):
            self.run_check()
