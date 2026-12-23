import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from tools import risks, review, demo
from tools.build_universal import ROOT

DAY = date(2027,1,6)
ROW = {'ID':'PO-1','Status':'Open','Required on site':'2027-03-01','Lead days':'60'}


def fill(root, number, rows, trim=0):
    path = next(root.glob(f'{number:02}-*.md'))
    lines = path.read_text(encoding='utf8').splitlines()
    i = next(i for i,x in enumerate(lines) if x.startswith('| ID |'))
    keys = risks.cells(lines[i])
    if trim:
        keys = keys[:-trim]
        lines[i] = '| '+' | '.join(keys)+' |'
        lines[i+1] = '|'+'---|'*len(keys)
    j = i+2
    while j < len(lines) and lines[j].startswith('|'):
        j += 1
    lines[i+2:j] = ['| '+' | '.join(str(r.get(k,'')) for k in keys)+' |' for r in rows]
    path.write_text('\n'.join(lines)+'\n',encoding='utf8')


def run_readonly(root, tool, *args):
    def snapshot():
        return {p:p.read_bytes() for p in root.rglob('*') if p.is_file()}
    before = snapshot()
    proc = subprocess.run([sys.executable,str(ROOT/'tools'/tool),*args],capture_output=True,
                          encoding='utf-8',env=dict(os.environ,PYTHONIOENCODING='cp1254'))
    assert before == snapshot()
    assert 'Traceback' not in proc.stderr
    return proc


class Orders(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)/'NB-DEMO'
        demo.create(self.root)

    def test_dates(self):
        for days,n,latest in [('',6,'2026-12-31'), ('5',11,'2026-12-26')]:
            row=ROW|{'Inspection days':days}
            o=review.supply(row,DAY)['order']
            self.assertEqual((o['deadline'],o['days_late']),(latest,n))
            self.assertIn(latest,risks.supply(row,DAY))
            if not days:
                self.assertIn('muayene payı hariç',str(o))
        for changes,state in [({'Order date':'2026-12-20'},'ordered'),({'PO and line':'PO'},'missing'),
                              ({'Order date':'2027-01-05'},'late'),({'Order date':'2027-01-07'},'future'),
                              ({'Lead days':'45'},'soon'),({'Latest order':'2026-12-25'},'overdue')]:
            self.assertEqual(review.order_window(ROW|changes,DAY)['state'],state)
        self.assertEqual(review.order_window(ROW|{'Latest order':'2026-12-25'},DAY)['days_late'],12)
        for status in ('Closed','Cancelled'):
            self.assertIsNone(review.order_window(dict(ROW,Status=status),DAY))

    def test_invalid(self):
        for key, values in [('Lead days',['-1','bad','1.5','1E3','1,000','50%']),
                            ('Order date',['bad','2027-02-29']),('Required on site',['TBD',''])]:
            for value in values:
                self.assertEqual(review.order_window(ROW|{key:value},DAY)['state'],'unknown')
        self.assertIsNone(review.order_window({'Lead days':'TBD'},DAY))
        fill(self.root,4,[ROW,dict(ROW,ID='po-1')])
        with self.assertRaises(ValueError):
            risks.register(self.root,4)

    def test_settings(self):
        p=self.root/'PROJECT-SETTINGS.md'
        template=(ROOT/'templates/settings/PROJECT-SETTINGS.md').read_text(encoding='utf8')
        fill(self.root,0,[dict(ID='R-1',Impact=4,Probability=4,Status='Open',Trend='Other')])
        fill(self.root,4,[ROW])
        self.assertEqual(risks.band(16),'High')
        for val in ['15/10/5','10/15/5','26/10/5','20/5/5','20/10/0','15.0/10/5']:
            p.write_text(template.replace('TBD','NB-DEMO').replace('| | | | |',f'| risk.bands | {val} | | |'),encoding='utf8')
            if val!='15/10/5':
                with self.assertRaisesRegex(ValueError,'risk.bands'):
                    risks.weekly(self.root,'NB-DEMO',str(DAY),True)
                continue
            proc=run_readonly(self.root,'risks.py',self.root,'NB-DEMO',str(DAY),'--five-level')
            self.assertEqual(proc.returncode,0,proc.stderr)
            out=json.loads(proc.stdout)
            self.assertEqual(out['risks'][0]['level'],'Critical')
            self.assertIn('Other',str(out))
            self.assertIn('yedek plan',str(out))
            self.assertIn('6 gün',str(out))
            self.assertIn('6 gün',run_readonly(self.root,'review.py','supply',self.root,'NB-DEMO',str(DAY)).stdout)

    def test_legacy(self):
        fill(self.root,0,[dict(ID='R-1',Status='Open',Impact=4,Probability=4)],2)
        fill(self.root,4,[ROW],3)
        self.assertNotIn('order',review.screen(self.root,'NB-DEMO',DAY,'supply')['rows'][0])
        self.assertEqual(risks.weekly(self.root,'NB-DEMO',str(DAY),True)['risks'][0]['level'],'High')

    def test_manual_and_evidence(self):
        for field in ('Received','Shipped','PO and line'):
            order=review.order_window(ROW|{field:'2027-01-03'},DAY)
            self.assertIn('sipariş tarihi eksik',str(order))
        for value,state in [('2027-01-20','soon'),('2027-01-21','planned'),
                            ('2027-01-06','soon'),('2027-01-05','overdue')]:
            order=review.order_window({'Latest order':value},DAY)
            self.assertEqual(order['state'],state)

    def test_reversed_dates(self):
        data=ROW|{'Shipped':'2027-01-05','Received':'2027-01-01'}
        self.assertIn('inconsistent',str(review.supply(data,DAY)))
        for value in ('TBD','-','N/A',''):
            self.assertEqual(review.order_window(ROW|{'Inspection days':value},DAY)['days_late'],6)

    def test_bad_scale_cli(self):
        fill(self.root,0,[dict(ID='R-2',Status='Open',Impact='5%',Probability='4')])
        proc=run_readonly(self.root,'risks.py',self.root,'NB-DEMO',str(DAY),'--five-level')
        self.assertNotEqual(proc.returncode,0)
        self.assertIn('R-2',proc.stderr)
        self.assertIn('Impact',proc.stderr)

    def test_deadline_with_bad_input(self):
        for key,value in [('Lead days','60 gün'),('Inspection days','5.0'),('Order date','bad')]:
            with self.subTest(field=key):
                row=ROW|{'Latest order':'2026-12-01',key:value}
                window=review.order_window(row,DAY)
                self.assertEqual(window['state'],'unknown')
                self.assertIsNone(window['days_late'])
                self.assertIn(key,str(window['notes']))
                self.assertIn('geçerli son sipariş tarihi 2026-12-01 geçmiş',str(window['notes']))
                self.assertIn('2026-12-01',risks.supply(row,DAY))
        self.assertNotIn('geçmiş',str(review.order_window(ROW|{'Latest order':str(DAY),'Lead days':'bad'},DAY)))
