from datetime import date
import re
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.claims import notice,review
from tools.build_universal import ROOT


class Claims(unittest.TestCase):
    def setUp(self):
        self.cut=date(2028,3,1)
        self.row={'ID':'VO-1','Clause':'DEMO 7','Trigger date':'2028-02-28','Counting':'Exclude',
                  'Notice days':'2','Notice ID':'L1','Requested EOT':'5','Granted EOT':'0'}
        self.letter={'ID':'L1','Service date':'2028-02-29','Guarantee expiry':'2028-03-05',
                     'Renew by':'2028-03-02','Warranty end':'2029-03-05'}

    def result(self):
        return notice(self.row,{'L1':self.letter},self.cut)

    def test_count(self):
        self.assertEqual(self.result()['days_to_earliest'],0)
        self.row['Counting']='Include'
        self.assertEqual(self.result()['days_to_earliest'],-1)
        self.row['Counting']='Business'
        self.assertIsNone(self.result()['calculated'])

    def test_evidence(self):
        self.assertFalse(self.result()['service_documented'])
        self.assertIsNone(self.result()['decision_backed_days'])
        self.letter['Service proof']='Receipt'
        self.row['Decision ref']='D1'
        self.assertTrue(self.result()['service_documented'])
        self.assertEqual(self.result()['decision_backed_days'],0)
        self.letter['Status']='Cancelled'
        self.assertFalse(self.result()['service_documented'])

    def test_conflict(self):
        self.letter['Notice deadline']='2028-02-29'
        self.assertIn('conflict',self.result()['review'][0])
        self.row['Notice days']='-1'
        with self.assertRaises(ValueError):
            self.result()

    def test_tracker(self):
        with TemporaryDirectory() as tmp:
            for num,record in [('00',{}),('12',self.row),('13',self.letter)]:
                src=next((ROOT/'templates/nb-tracker').glob(num+'-*.md'))
                doc=re.sub(r'\| Hull ID and yard \|[^|]*\|','| Hull ID and yard | DEMO |',src.read_text())
                lines=doc.splitlines()
                if record:
                    i=next(i for i,line in enumerate(lines) if line.startswith('| ID |'))
                    lines[i+2]='|'+'|'.join(record.get(k.strip(),'') for k in lines[i].strip('|').split('|'))+'|'
                (Path(tmp)/src.name).write_text('\n'.join(lines))
            data=review(Path(tmp),'DEMO',self.cut)
            self.assertEqual([e['days_left'] for e in data['events']],[1,4])
            self.assertEqual(data['claims'][0]['requested_days'],5)
            with self.assertRaises(ValueError):
                review(Path(tmp),'OTHER',self.cut)
