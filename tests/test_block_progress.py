import tempfile
import unittest
from datetime import date
from pathlib import Path

from tools.build_universal import ROOT
from tools.block_progress import calculate, planned, render

DAY = '2027-01-06'


def line(row):
    return '| ' + ' | '.join(map(str, row)) + ' |'


class BlockProgress(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        charter = next((ROOT / 'templates/nb-tracker').glob('00-*.md'))
        (self.root / charter.name).write_text(charter.read_text().replace(
            '| Hull ID and yard |  |', '| Hull ID and yard | NB-DEMO |'))
        self.file = self.root / 'BLOCK-PROGRESS.md'
        self.master = (ROOT / 'templates/production' / self.file.name).read_text()
        self.stages = [['ST-01', 'Kesim', 10], ['ST-02', 'Blok imalat', 60],
                       ['ST-03', 'Erection', 30]]
        self.blocks = [['B01', '', 100, ''], ['B02', '', 300, '']]
        self.rows = []
        for block, stage, reported, accepted, dates, proof in [
            ('B01', 'ST-01', 100, 100, (1,5,1,5,1,5), 'QC-001'),
            ('B01', 'ST-02', 50, 40, (1,11,2,12,2,None), 'QC-002'),
            ('B01', 'ST-03', 0, 0, (12,20,13,21,None,None), ''),
            ('B02', 'ST-01', 40, 30, (1,11,2,12,3,None), 'QC-004'),
            ('B02', 'ST-02', 0, 0, (12,22,13,23,None,None), ''),
            ('B02', 'ST-03', 0, 0, (23,30,24,31,None,None), ''),
        ]:
            self.rows.append([block, stage, reported, accepted,
                              *(f'2027-01-{d:02}' if d else '' for d in dates), proof, DAY])

    def run_report(self, hull='NB-DEMO'):
        text = self.master
        for width, rows in zip((5, 3, 4, 12), ([[hull, DAY, 'A', 'B', 't']], self.stages, self.blocks, self.rows)):
            blank = line([''] * width)
            text = text.replace('\n'+blank+'\n', '\n'+'\n'.join(map(line, rows))+'\n', 1)
        self.file.write_text(text + '\n' + line([DAY, 'B01/ST-01', '', 100, 'QC-001', '']) + '\n')
        result = calculate(self.root)
        self.assertEqual(self.file.read_text(), text + '\n' + line([DAY, 'B01/ST-01', '', 100, 'QC-001', '']) + '\n')
        return result

    def test_totals(self):
        out = self.run_report()
        for key, numbers in [('base',[65.91,13.64,0,14.77]), ('revised',[59.09,11.36,0,12.73]),
                             ('reported',[55,12.5,0,13]), ('accepted',[47.5,10,0,10.75])]:
            s = out['series'][key]
            self.assertEqual(s['coverage'], 100)
            self.assertEqual([*s['stages'].values(), s['hull']], numbers)
        self.assertEqual(out['comparisons']['accepted-base']['pp'], -4.02)
        self.assertEqual(out['comparisons']['accepted-revised']['pp'], -1.98)
        self.assertEqual(out['warnings'], [])
        self.assertIn('Tekne blok imalat ilerlemesi', render(out))
        self.assertIn('doğrusal', render(out))

    def test_inclusive(self):
        d = date.fromisoformat(DAY)
        self.assertEqual(round(float(planned(d.replace(day=1), d.replace(day=11), d)), 2), 54.55)
        for day, expected in [(5,0),(6,100),(7,100)]:
            self.assertEqual(planned(d,d,d.replace(day=day)), expected)

    def test_intersection(self):
        self.rows[-1][6:8] = ['', '']
        o = self.run_report()
        self.assertIsNone(o['series']['revised']['hull'])
        self.assertEqual(o['series']['base']['hull'], 14.77)
        self.assertEqual(o['series']['reported']['hull'], 13)
        for key, val in [('reported',16.77),('accepted',13.87)]:
            c = o['comparisons'][key+'-revised']
            self.assertEqual((c['coverage'], c['plan'], c['actual']), (77.5,16.42,val))
        self.assertIn('Hesaplanabilen kapsam', render(o))

    def test_unknown_mass(self):
        for bad in ['',0,'?',-1,'NaN']:
            self.blocks[1][2] = bad
            o = self.run_report()
            self.assertEqual(o['excluded'], ['B02'])
            self.assertIn('tonajı bilinen bloklar', render(o))
            for s in o['series'].values():
                self.assertIsNone(s['coverage'])
                self.assertIsNone(s['hull'])
            self.assertEqual(o['series']['reported']['scope'], 40)

    def test_undefined(self):
        for row in self.rows:
            row[6:8] = ['', '']
            if row[1]=='ST-03':
                row[4:6] = ['', '']
        o = self.run_report()
        self.assertEqual(o['warnings'], [])
        self.assertIsNone(o['comparisons']['accepted-revised']['pp'])
        self.assertIn('Revize plan tanımlı değil', render(o))
        self.assertIn('Plan tanımlı değil', render(o))

    def test_evidence_and_blank(self):
        self.rows[1][10] = 'TBD'
        o = self.run_report()
        self.assertIn('B01/ST-02', render(o))
        self.assertTrue(o['warnings'])
        self.assertEqual(o['series']['accepted']['coverage'],85)
        self.assertEqual(o['series']['reported']['hull'],13)
        self.rows[2][3] = ''
        self.assertEqual(self.run_report()['series']['accepted']['coverage'],77.5)

    def test_variable_and_missing(self):
        self.stages = [['ST-01','Kesim',100]]
        self.rows = self.rows[::3]
        self.assertEqual(self.run_report()['series']['reported']['hull'],55)
        self.rows.pop()
        o = self.run_report()
        self.assertTrue(o['warnings'])
        s = o['series']['reported']
        self.assertEqual((s['hull'],s['coverage'],s['missing']), (None,25,['B02/ST-01']))

    def test_stops(self):
        with self.assertRaises(ValueError):
            self.run_report('OTHER')
        for col, bad in [(2,101),(3,-1),(2,'NaN')]:
            old = self.rows[0][col]
            self.rows[0][col] = bad
            with self.assertRaises(ValueError):
                self.run_report()
            self.rows[0][col] = old
        self.rows.append(self.rows[0])
        with self.assertRaises(ValueError):
            self.run_report()
        self.rows.pop()
        self.stages[0][2] = 9
        with self.assertRaises(ValueError):
            self.run_report()

    def test_late(self):
        for i in (1,3,4):
            self.rows[i][4:6] = self.rows[0][4:6]
        self.rows[1][6:8] = ['', '']
        self.rows[3][6:8] = self.rows[0][4:6]
        self.rows[4][6:8] = ['2027-01-01', DAY]
        self.assertEqual(self.run_report()['late'], [
            ('B01/ST-02','base','2027-01-05',50), ('B02/ST-01','revised','2027-01-05',40)])

    def test_flags(self):
        self.rows[0][8:10] = ['', '']
        self.rows[1][8:10] = ['2027-01-08',DAY]
        self.rows[1][3] = 60
        self.rows[2][4:6] = ['2027-01-12', DAY]
        o = self.run_report()
        self.assertEqual(len(o['warnings']),6)
        self.assertIsNone(o['series']['base']['hull'])
        self.assertNotIn('B01/ST-03', str(o['late']))

    def test_tiny_gap_not_displayed_as_full(self):
        self.blocks[0][2] = '0.01'
        self.rows[0][3] = ''
        o = self.run_report()
        self.assertIsNone(o['series']['accepted']['hull'])
        self.assertIn('Kabul edilen · Kapsam <%100', render(o))
        self.assertTrue(o['series']['accepted']['partial'])

    def test_no_valid_tonnes(self):
        for block in self.blocks:
            block[2] = ''
        o = self.run_report()
        self.assertIsNone(o['series']['reported']['scope'])
        self.assertIsNone(o['comparisons']['accepted-base']['pp'])
        self.assertEqual(o['excluded'], ['B01', 'B02'])

    def test_cli_snapshot(self):
        import json
        import subprocess
        import sys

        self.run_report()
        before = {p: p.read_bytes() for p in self.root.iterdir()}
        cmd = [sys.executable, str(ROOT / 'tools/block_progress.py'), str(self.root)]
        report = subprocess.check_output(cmd, text=True)
        self.assertIn('Tekne %13,00', report)
        self.assertIn('Tekne %10,75', report)
        obj = json.loads(subprocess.check_output(cmd + ['--json'], text=True))
        self.assertEqual(obj['series']['base']['hull'], 14.77)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.iterdir()})

    def test_truncated_row(self):
        self.rows[0].pop()
        with self.assertRaises(ValueError):
            self.run_report()
