import json
import re
import unittest
import test_block_progress as blocks
from test_orders import fill, run_readonly, ROW
from test_sources import catalog
from tools.build_universal import ROOT

DAY='2027-01-06'


class Owner(unittest.TestCase):
    def setUp(self):
        self.demo=blocks.BlockProgress()
        self.demo.setUp()
        self.addCleanup(self.demo.doCleanups)
        self.root=self.demo.root
        self.out=self.demo.run_report()
        for num in (1,3,4,9,13):
            src=next((ROOT/'templates/nb-tracker').glob(f'{num:02}-*.md'))
            (self.root/src.name).write_bytes(src.read_bytes())
        common={'Owner':'Person-DEMO','Next action':'Private-DEMO','Updated':'2027-01-05',
                'Evidence':'PRICE-DEMO 90000','Status':'Open'}
        fill(self.root,0,[common|{'ID':'R-1','Probability':5,'Impact':5,'Threat or opportunity':'Risk-DEMO'}])
        fill(self.root,4,[common|ROW|{'Package and tag':'Order-DEMO','Maker':'Contractor-DEMO'}])
        fill(self.root,3,[common|{'ID':'C-01','Authority':'Class'},common|{'ID':'F-02','Authority':'Flag'}])
        fill(self.root,1,[common|{'ID':'M-1','Forecast':'2027-01-20'},common|{'ID':'M-2','Forecast':'2027-01-21'}])
        fill(self.root,9,[common|{'ID':'I-1','Scheduled date':'2027-01-07'}])
        fill(self.root,13,[common|{'ID':'D-1','Decision or defect':'Owner decision: DEMO'},
                           common|{'ID':'D-2','Decision or defect':'Other'}])

    def report(self,*args,fail=False):
        result=run_readonly(self.root,'owner_report.py',self.root,'NB-DEMO',DAY,*args)
        if fail:
            self.assertNotEqual(result.returncode,0)
            return result.stderr
        self.assertEqual(result.returncode,0,result.stderr)
        return result.stdout

    def test_owner(self):
        en=self.report()
        tr=self.report('--lang','tr')
        self.assertIn('Taslak, gönderilmedi',tr)
        self.assertIn('Draft, not sent',en)
        for value in ('14.77','12.73','13.00','10.75','−4.02','−1.98','C-01','M-1','I-1','D-1'):
            self.assertIn(value,en)
        self.assertEqual(re.findall(r'\d+',en),re.findall(r'\d+',tr))
        for hidden in ('Person-DEMO','Private-DEMO','PRICE-DEMO','90000','Contractor-DEMO',
                       'Order-DEMO','Risk-DEMO','F-02','M-2','D-2','R-1','PO-1'):
            self.assertNotIn(hidden,en)
        self.assertIn('Critical risks · 1',en)
        self.assertIn('Overdue orders · 1',en)
        detail=self.report('--details','risks,orders')
        self.assertIn('Risk-DEMO',detail)
        self.assertIn('Order-DEMO',detail)
        self.assertNotIn('Private-DEMO',detail)

    def test_missing(self):
        for num in ('03','04'):
            next(self.root.glob(num+'-*')).unlink()
        self.assertGreaterEqual(self.report('--lang','tr').count('veri yok'),2)

    def test_limit(self):
        self.demo.stages=[['ST-01','Cut',100]]
        self.demo.blocks=[[f'B{i}', '',100,''] for i in range(7)]
        self.demo.rows=[[f'B{i}','ST-01',40,0,'2027-01-01','2027-01-04','','','2027-01-02','','',DAY]
                        for i in range(7)]
        self.demo.run_report()
        out=self.report()
        self.assertIn('+2',out)
        self.assertEqual(out.count('/ST-01'),5)

    def test_unknown(self):
        self.demo.mark_na()
        self.demo.rows[0][11]='2027-02-01'
        self.demo.rows.pop()
        self.demo.run_report()
        catalog(self.root,[['S','Order','','QC',7,'2026-12-20','','Yes','04']],[])
        fill(self.root,4,[ROW|{'Lead days':'1E3'}])
        out=self.report('--lang','tr')
        for token in ['Uygulanmaz','eksik','sonra','eski veri','değerlendirilemedi']:
            self.assertIn(token,out)

    def test_previous(self):
        old=self.root/'previous.json'
        self.out['date']='2027-01-01'
        self.out['series']['reported']['hull']=10
        old.write_text(json.dumps(self.out),encoding='utf8')
        self.assertIn('+3.00',self.report('--previous',old))
        self.out['date']=DAY
        old.write_text(json.dumps(self.out),encoding='utf8')
        self.report('--previous',old,fail=True)

    def test_invalid(self):
        fill(self.root,9,[{'ID':'I-1','Scheduled date':'bad'},{'ID':'I-2','Scheduled date':'TBD'}])
        fill(self.root,0,[{'ID':'R-1','Impact':'5%','Probability':'4'}])
        self.assertIn('unassessed',self.report())
        fill(self.root,3,[{'ID':'A'},{'ID':'a'}])
        self.report(fail=True)

    def test_future_and_invalid_dates(self):
        fill(self.root,1,[{'ID':'M-1','Forecast':'bad','Baseline':'2027-01-12'},
                          {'ID':'M-2','Actual':'2027-01-08','Updated':'2027-01-08'}])
        fill(self.root,4,[ROW|{'Lead days':'1,000'},dict(ROW,ID='PO-2',Shipped='2027-01-02')])
        text=self.report()
        self.assertIn('after cutoff',text)
        self.assertIn('M-1 · Forecast',text)
        self.assertIn('M-2 · Actual',text)
        self.assertIn('unassessed 2',text)

    def test_ambiguous_progress(self):
        self.demo.mark_na()
        self.demo.rows[3][10]=''
        self.demo.rows[3][4:6]=['2027-01-05','2027-01-04']
        self.demo.run_report()
        self.assertIn('unverified exclusion',self.report())
        self.assertIn('Uygulanmaz kaydı doğrulanmadı',self.report('--lang','tr'))

    def test_no_block_data(self):
        self.demo.file.unlink()
        self.assertIn('BLOCK-PROGRESS · no data',self.report())

    def test_sensitive_default(self):
        fill(self.root,13,[{'ID':'D-3','Decision or defect':'Armatör kararı: PRICE-DEMO 12345'}])
        self.assertNotIn('12345',self.report())
        self.assertIn('D-3',self.report())
        self.assertNotIn('Order-DEMO',self.report('--details','risks'))
        self.assertNotIn('Risk-DEMO',self.report('--details','orders'))

    def test_owner_block_mass(self):
        old = self.root/'previous.json'
        data = self.out | {'date':'2027-01-01','block_tonnes':{'B01':300,'B02':100}}
        old.write_text(json.dumps(data),encoding='utf-8')
        self.assertIn('Scope changed',self.report('--previous',old))
        del data['block_tonnes']
        old.write_text(json.dumps(data),encoding='utf-8')
        self.assertIn('blok tonajı değişimi denetlenemedi',self.report('--lang','tr','--previous',old))

    def test_society_names(self):
        names = ['Türk Loydu',"Lloyd's Register",'Bureau Veritas','American Bureau of Shipping',
                 'China Classification Society','Croatian Register of Shipping','Det Norske Veritas',
                 'Indian Register of Shipping','Korean Register','Nippon Kaiji Kyokai',
                 'Polish Register of Shipping','Registro Italiano Navale','Lloyd’s Register']
        for name in names:
            with self.subTest(name=name):
                fill(self.root,3,[{'ID':'C-01','Authority':name}])
                self.assertNotIn('unassessed',self.report())
        fill(self.root,3,[{'ID':'C-01','Authority':'Flag Administration'},
                          {'ID':'C-02','Authority':'Bayrak İdaresi'},
                          {'ID':'C-03','Authority':''},{'ID':'C-04','Authority':'Other'}])
        out=self.report()
        self.assertNotIn('C-01',out)
        self.assertNotIn('C-02',out)
        self.assertIn('C-03 · Authority',out)
        self.assertIn('C-04 · Authority',out)

    def test_owner_unprefixed_count(self):
        fill(self.root,13,[{'ID':'D-1','Status':'Open','Decision or defect':'Owner decision: hidden'},
                           {'ID':'D-2','Status':'Open','Decision or defect':'Private-DEMO'},
                           {'ID':'D-3','Status':'Closed','Decision or defect':'closed'}])
        text=self.report('--lang','tr')
        self.assertIn('öneksiz açık kayıt 1',text)
        self.assertIn('D-1',text)
        for token in ('D-2','D-3','hidden','Private-DEMO'):
            self.assertNotIn(token,text)

    def test_missing_plan(self):
        for row in self.demo.rows:
            row[4:8]=['']*4
        self.demo.run_report()
        self.assertIn('Plan tarihi yok, gecikme kontrol edilemedi · 5 iş',self.report('--lang','tr'))
        self.assertIn('5 tasks',self.report())

    def test_scope_and_weekly(self):
        self.assertNotIn('Hesaplanabilen kapsam',self.report('--lang','tr'))
        self.demo.rows[-1][2]=''
        self.demo.rows[1][2]=40
        prev=self.root/'previous.json'
        prev.write_text(json.dumps(self.demo.run_report(report='2027-01-05')),encoding='utf-8')
        self.demo.rows[1][2]=50
        self.demo.run_report()
        text=self.report('--lang','tr','--previous',prev)
        self.assertIn('Hesaplanabilen kapsam 16,77 (kapsam %77,50)',text)
        self.assertIn('Ortak kapsamda fark',text)
        self.assertIn('+1,94',text)
        self.assertNotIn('hesaplanamadı',text)
        self.demo.blocks.append(['B03','','',''])
        self.demo.run_report()
        self.assertIn('tonajı bilinen bloklar',self.report('--lang','tr'))
