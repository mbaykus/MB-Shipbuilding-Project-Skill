from tools import risks as r
from tools.build_universal import ROOT
import unittest


class Risks(unittest.TestCase):
    def test_charter(self):
        root=ROOT/'templates/nb-tracker'
        self.assertEqual(r.register(root,0),[])
        with self.assertRaises(ValueError):
            r.charter(root,'NB-026')

    def test_scores(self):
        self.assertIsNone(r.score('TBD',5))
        self.assertEqual(r.score('4',5),20)
        for v in (0,6,1.5,True):
            with self.assertRaises(ValueError):
                r.score(v,4)

    def test_matrix(self):
        self.assertEqual([r.band(i) for i in [4,5,10,20,None]],['Low','Moderate','High','Critical','Unrated'])
        rows=[dict(ID='R1',Probability=4,Impact=5),dict(ID='R2'),dict(ID='R3',Status='Closed')]
        result=r.matrix(rows)
        self.assertEqual(result['grid'][3][4],['R1'])
        self.assertEqual(result['unrated'],['R2'])

    def test_schedule(self):
        row=dict(Baseline='2028-02-28',Forecast='2028-03-01')
        self.assertEqual(r.schedule(row),'Forecast +2 calendar days')
        self.assertIsNone(r.schedule(dict(row,Actual='2028-03-01')))
        self.assertEqual(r.schedule({}),'Verify dates')

    def test_supply(self):
        row={'Promised arrival':'2027-03-02','Required on site':'2027-03-01'}
        self.assertIn('1 day',r.supply(row))
        row['Required on site']='2027-03-02'
        self.assertEqual(r.supply(row),'No arrival buffer')

    def test_hold(self):
        row={'Status':'Closed','Point type':'Hold','Release ref':'TBD'}
        self.assertIn('Escalate',r.technical(9,row))
        row['Release ref']='REL-123'
        self.assertIsNone(r.technical(9,row))
        self.assertTrue(r.technical(11,row))

    def test_actions(self):
        for due,expected in [('01','Today'),('08','Next 7 days'),('09','Later')]:
            result=r.actions(dict(Due='2027-05-'+due),'2027-05-01')
            self.assertEqual(result['timing'],expected)
            self.assertIn('Residual risk',result['missing'])

    def test_weekly_sister(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from tools import create_sister_ship as ship
        from tools import wbs
        with TemporaryDirectory() as tmp:
            template=dict(name='Basic',revision='1.0',definitions={'reports':['Weekly']})
            args=(template,'NB-025','NB-026',['reports'])
            root=ship.create(Path(tmp).resolve(),*args,ship.plan(*args))/'nb-tracker'
            wbs.publish(root/'WBS.json',[dict(Hull='NB-026',Code='01',Title='Engine',Package='WP-20',Discipline='Pipe')])
            def add(number, **values):
                f=next(root.glob(f'{number:02}-*.md'))
                lines=f.read_text().splitlines()
                i=next(i for i,line in enumerate(lines) if line.startswith('| ID |') and 'Evidence' in line)
                lines[i+2]='| '+' | '.join(values.get(k,'') for k in r.cells(lines[i]))+' |'
                f.write_text('\n'.join(lines)+'\n')
            add(0,ID='RSK-0001',Probability='4',Impact='5',Due='2027-01-03',Status='Open',
                **{'Related IDs':'WP-20, PO-0001','Threat or opportunity':'Late pump'})
            add(4,ID='PO-0001',Status='Open',**{'Promised arrival':'2027-01-08','Required on site':'2027-01-05'})
            add(9,ID='ITP-0001',Status='Closed',**{'Point type':'Hold'})
            before={f:f.read_bytes() for f in root.rglob('*') if f.is_file()}
            out=r.weekly(root,'NB-026','2027-01-04',True)
            self.assertEqual(out['unavailable'],[])
            self.assertIn('WP-20',out['risks'][0]['related'])
            self.assertEqual(out['risks'][0]['level'],'Critical')
            self.assertEqual(out['risks'][0]['timing'],'Overdue')
            self.assertEqual(out['candidates'][0]['linked'],['RSK-0001'])
            self.assertEqual(len(out['escalations']),1)
            self.assertEqual(before,{f:f.read_bytes() for f in root.rglob('*') if f.is_file()})

    def test_interrupted_or_duplicate_header(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from datetime import date
        from tools import demo, completion
        with TemporaryDirectory() as tmp:
            root=Path(tmp)/'demo'
            demo.create(root)
            path=next(root.glob('11-*.md'))
            original=path.read_text()
            for broken in (original.replace('| NCR-0001 |','Vardiya notu\n| NCR-0001 |'),
                           original.replace('| Next action |','| Status |'),
                           original.replace('| Next action |','| status |')):
                path.write_text(broken)
                with self.assertRaisesRegex(ValueError,r'11-.* L\d+'):
                    r.register(root,11)
                out=r.weekly(root,'NB-DEMO','2028-03-02')
                self.assertNotIn('11',out['coverage'])
                self.assertFalse(out['coverage_complete'])
                self.assertTrue(out['unavailable'][0].startswith('11 '))
                with self.assertRaises(ValueError):
                    completion.review(root,'NB-DEMO',date(2028,3,2),'handover',['SW-01'])
            path.write_text(original.replace('| NCR-0001 |','\n| NCR-0001 |')+'\nEnd note\n')
            self.assertEqual(r.register(root,11)[0]['ID'],'NCR-0001')
            self.assertTrue(r.weekly(root,'NB-DEMO','2028-03-02')['coverage_complete'])

    def test_weekly_closed_work_with_adverse_result(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from tools import demo
        with TemporaryDirectory() as tmp:
            root=Path(tmp)/'demo'
            demo.create(root)
            path=next(root.glob('05-*.md'))
            path.write_text(path.read_text().replace('Demo pass','Başarısız'))
            out=r.weekly(root,'NB-DEMO','2028-03-02')
            self.assertIn('WLD-0001',[item['source'] for item in out['candidates']])

    def test_large_register_preserves_order_and_rejects_duplicate(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            path=root/'11-data.md'
            header='| ID | Evidence | Status |\n|---|---|---|\n'
            rows=''.join(f'| NCR-{i:05} | Ref | Open |\n' for i in range(10000))
            path.write_text(header+rows)
            self.assertEqual(r.register(root,11)[-1]['ID'],'NCR-09999')
            path.write_text(header+rows+'| NCR-09999 | Ref | Open |\n')
            self.assertRaisesRegex(ValueError,'duplicate ID',r.register,root,11)
