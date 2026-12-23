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


class Handover(Tracker):
    def setUp(self):
        super().setUp()
        self.mode='handover'
        self.key='SW-01'
        self.install=self.add(6,'S1',**{'Installation check':'Pass','Test pack':'TP1','Reinstatement':'R1'})
        self.add(9,'I1',**{'Plan rev and step':'2A','Point type':'Hold','Result':'Pass','Release ref':'L1'})
        for stage in ('MC','COM','HO'):
            row=self.add(10,stage+'1',**{'Package ID':self.key,'Stage':stage,'Procedure rev':'A',
                        'Witness and verdict':'Demo pass','Stage date':'2028-03-01','Signed ref':'P-'+stage})
            if stage=='MC':
                row['Related IDs']='S1, I1'
            elif stage=='COM':
                self.trial=row
                row.update({'Prerequisite IDs':'MC1','Measured':'5 bar','Target and units':'5 bar'})
            else:
                self.transfer=row
                row.update({'Receiving party':'Demo','Dossier ref':'D1'})

    def test_retest_cycle(self):
        self.trial['Retest ID']='COM2'
        self.add(10,'COM2',**{k:v for k,v in self.trial.items() if k not in ('ID','Retest ID')},
                 **{'Retest ID':'COM1'})
        out=self.run_check()[0]
        self.assertEqual(out['attention_ids'],['COM1','COM2'])
        self.assertIn('Retest cycle',' '.join(out['issues']))

    def test_measurement_review(self):
        self.trial['Measured']='2 bar'
        out=self.run_check()[0]
        self.assertIn('COM1',out['attention_ids'])
        self.assertIn('not checked',out['measurement_scope'])
        self.assertEqual(out['index'][0]['fields']['Measured'],'2 bar')

    def test_indirect_ncr(self):
        self.data[9][0]['Related IDs']='NCR-001'
        self.add(11,'NCR-001',Status='Open')
        self.add(11,'NCR-002',Status='Open')
        out=self.run_check()[0]
        self.assertEqual(out['attention_ids'],['NCR-001'])

    def test_complete_index(self):
        out=self.run_check()[0]
        self.assertFalse(out['issues'] or out['attention_ids'])
        self.assertEqual(out['stages']['COM'],['COM1'])
        self.assertEqual(len(out['index']),5)

    def test_mismatch(self):
        self.transfer['Package ID']='SW-010'
        self.trial['Retest ID']='HO1'
        out=self.run_check()[0]
        self.assertFalse(out['stages']['HO'])
        self.assertIn('COM1',out['attention_ids'])

    def test_retest_history(self):
        self.trial['Witness and verdict']='Demo failed'
        self.trial['Retest ID']='COM2'
        self.add(10,'COM2',**{k:v for k,v in self.trial.items() if k not in ('ID','Retest ID','Witness and verdict')},
                 **{'Witness and verdict':'Pass'})
        out=self.run_check()[0]
        self.assertEqual(out['stages']['COM'],['COM1','COM2'])
        self.assertEqual(out['attention_ids'],['COM1'])

    def test_timing_and_evidence(self):
        self.transfer['Stage date']='2028-02-28'
        self.transfer['Signed ref']='TBD'
        self.trial['Stage date']='2028-03-03'
        self.install['Reinstatement']=''
        out=self.run_check()[0]
        self.assertTrue(out['issues'])
        self.assertEqual(out['attention_ids'],['COM1','HO1','S1'])

    def test_open_punch(self):
        self.add(11,'P1',Status='Open',**{'Related IDs':'COM1','Severity':'A'})
        self.trial['Prerequisite IDs']='MC1, I2'
        self.assertEqual(self.run_check()[0]['attention_ids'],['I2','P1'])

    def test_hold_aliases(self):
        from tools.risks import technical
        step=self.data[9][0]
        for alias in ('H',' hp ','Hold','Hold Point','Bekleme noktası'):
            step.update({'Point type':alias,'Release ref':''})
            self.assertIn('I1',self.run_check()[0]['attention_ids'])
            self.assertIn('Escalate',technical(9,step))

    def test_verdict_language(self):
        for value in ('Başarısız','BAŞARISIZ','QC failed','Kabul edilmedi','?','QC pending','Not passed'):
            self.trial['Witness and verdict']=value
            self.assertIn('COM1',self.run_check()[0]['attention_ids'],value)
        for value in ('QC pass','QC • Başarılı','Kabul','Passed'):
            self.trial['Witness and verdict']=value
            self.assertNotIn('COM1',self.run_check()[0]['attention_ids'],value)

    def test_blank_before_ncr(self):
        self.add(11,'N1',Status='Open',**{'Related IDs':'S1'})
        self.run_check()
        path=next(self.root.glob('11-*.md'))
        path.write_text(path.read_text().replace('|N1|','\n  \n|N1|'))
        out=review(self.root,'DEMO',date(2028,3,2),self.mode,[self.key])
        self.assertEqual(out['reviews'][0]['attention_ids'],['N1'])

    def test_cycle(self):
        self.trial['Prerequisite IDs']='HO1'
        self.transfer['Prerequisite IDs']='COM1'
        data=self.run_check()[0]
        self.assertIn('COM1 → HO1 → COM1',' '.join(data['issues']))
        self.trial['Prerequisite IDs']='MC1'
        self.trial['Related IDs']='HO1'
        self.assertFalse(self.run_check()[0]['issues'])


class FinalResults(unittest.TestCase):
    def test_technical_and_trial_outcomes(self):
        from tools.completion import findings
        from tools.risks import technical
        fields={5:'Report and result',6:'Installation check',7:'Spec and result',
                8:'Test result and units',10:'Witness and verdict'}
        for number,field in fields.items():
            row={'Status':'Closed','Evidence':'E1','Updated':'2028-03-02','Procedure rev':'2'}
            for result in ('Başarısız','Kabul edilmedi / Pass','Conditional pass',
                           'ŞARTLI KABUL','Not OK / Pass','Failed then passed','?','Pass?'):
                row[field]=result
                self.assertTrue(findings(number,row,date(2028,3,2)),(field,result))
                self.assertTrue(technical(number,row))
            for result in ('QC pass','R1 • Başarılı','KABUL','QC uygun'):
                row[field]=result
                self.assertFalse(findings(number,row,date(2028,3,2)),(field,result))
                self.assertIsNone(technical(number,row))
