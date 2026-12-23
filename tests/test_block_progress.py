import json
import os
import subprocess
import sys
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
        (self.root / charter.name).write_text(charter.read_text(encoding='utf-8').replace(
            '| Hull ID and yard |  |', '| Hull ID and yard | NB-DEMO |'), encoding='utf-8')
        self.file = self.root / 'BLOCK-PROGRESS.md'
        self.master = (ROOT / 'templates/production' / self.file.name).read_text(encoding='utf-8')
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

    def run_report(self, hull='NB-DEMO', report=DAY):
        text = self.master
        for width, rows in zip((5, 3, 4, 12), ([[hull, report, 'A', 'B', 't']], self.stages, self.blocks, self.rows)):
            blank = line([''] * width)
            text = text.replace('\n'+blank+'\n', '\n'+'\n'.join(map(line, rows))+'\n', 1)
        self.file.write_text(text + '\n' + line([DAY, 'B01/ST-01', '', 100, 'QC-001', '']) + '\n', encoding='utf-8')
        result = calculate(self.root)
        self.assertEqual(self.file.read_text(encoding='utf-8'), text + '\n' + line([DAY, 'B01/ST-01', '', 100, 'QC-001', '']) + '\n')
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
        self.assertCountEqual(o['warnings'], [
            'B01/ST-01 · İlerleme var, gerçek başlangıç yok',
            'B01/ST-01 · %100, gerçek bitiş yok',
            'B01/ST-02 · Kabul edilen bildirilenden yüksek',
            'B01/ST-02 · Gerçek bitişi başlangıçtan önce',
            'B01/ST-02 · Gerçek tarih rapor tarihinden sonra',
            'B01/ST-03 · Baz plan bitişi başlangıçtan önce',
        ])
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
        self.run_report()
        before = {p: p.read_bytes() for p in self.root.iterdir()}
        cmd = [sys.executable, str(ROOT / 'tools/block_progress.py'), str(self.root)]
        report = subprocess.check_output(cmd, encoding='utf-8')
        self.assertIn('Tekne %13,00', report)
        self.assertIn('Tekne %10,75', report)
        obj = json.loads(subprocess.check_output(cmd + ['--json'], encoding='utf-8'))
        self.assertEqual(obj['series']['base']['hull'], 14.77)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.iterdir()})

    def test_truncated_row(self):
        self.rows[0].pop()
        with self.assertRaises(ValueError):
            self.run_report()

    def test_mass_summary(self):
        out = self.run_report()
        self.assertEqual((out['block_count'], out['total_tonnes']), (2, 400))
        self.assertIn('2 blok · 400 t', render(out))

    def test_ambiguous_mass(self):
        for raw, expected in [('1.200', '1,2'), ('1,200', '1,2'), ('185.250', '185,25')]:
            with self.subTest(raw=raw):
                self.blocks[0][2] = raw
                self.blocks[1][2] = '185,250'
                out = self.run_report()
                lines = render(out).splitlines()
                self.assertIn(f'B01 {raw} = {expected} t okundu', lines[2])
                self.assertIn('B02 185,250 = 185,25 t okundu', lines[2])
                self.assertEqual(render(out).count('Tonaj yazımını kontrol edin'), 1)
                self.assertAlmostEqual(out['total_tonnes'], float(expected.replace(',', '.'))+185.25)

    def test_plain_mass(self):
        for raw in ('1200', '1200.5', '100,5', '0.125'):
            self.blocks[0][2] = raw
            out = self.run_report()
            self.assertNotIn('Tonaj yazımını kontrol edin', render(out))
            self.assertEqual(out['block_count'], 2)
        for raw in ('1.234,5', '1E+3', '1_000', '9E+999999'):
            self.blocks[0][2] = raw
            out = self.run_report()
            self.assertEqual(out['excluded'], ['B01'])
            self.assertEqual((out['block_count'], out['total_tonnes']), (1, 300))

    def test_bad_numbers(self):
        for raw in ('1E+1', '1.234,5', '50%', '101'):
            with self.subTest(raw=raw):
                self.rows[3][2] = raw
                with self.assertRaisesRegex(ValueError, 'B02/ST-01 Reported.*0–100.* / .*%'):
                    self.run_report()
        self.rows[3][2] = 40
        self.stages[0][2] = '1E+1'
        with self.assertRaisesRegex(ValueError, 'ST-01 Weight.*0–100.* / '):
            self.run_report()

    def test_report_format(self):
        for bad in ('20270106', '2027-02-30', ''):
            with self.assertRaisesRegex(ValueError, 'Report date.*YYYY-MM-DD.* / '):
                self.run_report(report=bad)

    def test_case_duplicates(self):
        for table, code in [(self.blocks, 'b01'), (self.stages, 'st-01'), (self.rows, 'b01')]:
            with self.subTest(code=code):
                table.append([code, *table[0][1:]])
                with self.assertRaisesRegex(ValueError, '(?i)'+code):
                    self.run_report()
                table.pop()

    def test_case_lookup(self):
        expected = self.run_report()
        self.rows[0][:2] = ['b01', 'st-01']
        self.assertEqual(self.run_report(), expected)
        self.rows[0][8] = ''
        self.assertIn('B01/ST-01', render(self.run_report()))

    def test_uncertain_late(self):
        finish = '2027-01-04'
        for dates in [('2027-01-02',''), ('2027-01-02','bad'), ('bad',finish),
                      (DAY,finish), ('','')]:
            with self.subTest(dates=dates):
                self.rows[1][5:8] = [finish,*dates]
                self.rows[1][2] = 50 if any(dates) else ''
                out = self.run_report()
                self.assertEqual(out['late'], [])
                self.assertEqual(len(out['late_unknown']), 1)
                report = render(out)
                self.assertIn('Kesin geciken iş yok, aşağıdakiler değerlendirilemedi.', report)
                self.assertNotIn('Mevcut verilerde tespit edilmedi.', report)
                section = report.split('Gecikmesi değerlendirilemeyen işler')[1]
                self.assertIn('B01/ST-02', section)
                self.assertIn(finish, section)
                self.assertIn('Revize' if any(dates) else 'Bildirilen', section)

    def test_mixed_delays(self):
        self.rows[0][7] = ''
        self.rows[1][7] = '2027-01-04'
        self.rows[3][7] = ''
        out = self.run_report()
        self.assertEqual(out['late'], [('B01/ST-02', 'revised', '2027-01-04', 50)])
        self.assertEqual(len(out['late_unknown']), 1)
        self.assertNotIn('Kesin geciken iş yok', render(out))

    def test_future_pairs(self):
        out = self.run_report(report='2027-01-03')
        self.assertIn('Bazı kayıtlar rapor tarihinden sonraya ait (6 çift). '
                      'İlerleme ve sapmalar bu tarihi yansıtmayabilir.', render(out).splitlines()[:4])
        self.assertEqual(out['series']['reported']['hull'], 13)
        self.rows[1][8] = '2027-01-07'
        self.assertIn('(1 çift)', render(self.run_report()).splitlines()[2])

    def test_missing_groups(self):
        self.blocks = [[f'B{i:03}', '', 1, ''] for i in range(200)]
        self.stages = [[f'ST-{i:02}', 'Kesim', '12.5'] for i in range(1,9)]
        self.rows = []
        out = self.run_report()
        self.assertEqual(len(out['series']['reported']['missing']), 1600)
        text = render(out)
        self.assertIn('ST-02 · 200 blok, tümü', text)
        self.assertLessEqual(max(map(len, text.splitlines())), 300)
        self.assertLess(len(text.splitlines()), 100)

    def test_partial_group(self):
        self.rows.pop()
        self.assertIn('ST-03 · 1 blok · B02', render(self.run_report()))

    def test_placeholders(self):
        from tools.risks import known
        for proof in ('Bekliyor', 'None', '?', 'yapılacak'):
            with self.subTest(proof=proof):
                self.assertFalse(known(proof))
                self.rows[1][10] = proof
                self.assertEqual(self.run_report()['series']['accepted']['coverage'], 85)
        self.assertTrue(known('QC-002'))
        self.assertTrue(known('QC-002 Bekliyor'))

    def test_cli_utf8(self):
        self.run_report()
        cmd = [sys.executable, str(ROOT / 'tools/block_progress.py'), str(self.root)]
        for opts in ([], ['--json']):
            with self.subTest(opts=opts):
                proc = subprocess.run(cmd + opts, env=dict(os.environ, PYTHONIOENCODING='cp1254'),
                                      capture_output=True, encoding='utf-8')
                self.assertEqual(proc.returncode, 0, proc.stderr)
                if opts:
                    self.assertEqual(json.loads(proc.stdout)['total_tonnes'], 400)
                else:
                    self.assertIn('−', proc.stdout)

    def test_overflow(self):
        from decimal import localcontext
        with localcontext() as ctx:
            ctx.Emax = 3
            with self.assertRaisesRegex(ValueError, 'Numeric.* / '):
                self.run_report()

    def baseline_only(self, start, finish, reported=40):
        self.rows[3][2] = reported
        self.rows[3][4:8] = [start, finish, '', '']
        return self.run_report()

    def assert_unknown_baseline(self, start, finish):
        out = self.baseline_only(start, finish)
        self.assertEqual(out['late'], [])
        self.assertEqual(out['late_unknown'], [
            dict(pair='B02/ST-01', reason='Baz plan bitişi eksik veya geçersiz',
                 source='base', finish=None, baseline_info=None)])
        text = render(out)
        self.assertNotIn('Mevcut verilerde tespit edilmedi.', text)
        self.assertIn('B02/ST-01 · Baz plan bitişi eksik veya geçersiz', text)

    def test_baseline_invalid_start(self):
        self.assert_unknown_baseline('01.01.2027', '2027-01-04')

    def test_baseline_invalid_finish(self):
        self.assert_unknown_baseline('2027-01-01', '04.01.2027')

    def test_baseline_inverted(self):
        self.assert_unknown_baseline('2027-01-05', '2027-01-04')

    def test_baseline_missing_finish(self):
        self.assert_unknown_baseline('2027-01-01', '')

    def test_baseline_finish_only(self):
        out = self.baseline_only('', '2027-01-04')
        self.assertEqual(out['late'], [('B02/ST-01', 'base', '2027-01-04', 40)])
        self.assertEqual(out['late_unknown'], [])

    def test_baseline_no_plan(self):
        out = self.baseline_only('', '')
        self.assertEqual((out['late'], out['late_unknown']), ([], []))

    def test_baseline_complete_invalid_start(self):
        out = self.baseline_only('01.01.2027', '2027-01-04', reported=100)
        self.assertEqual((out['late'], out['late_unknown']), ([], []))

    reason = 'Panel yok, plan notu P-01'
    hint = ('Bu işlerden yapılmayacak olan varsa Bildirilen % hücresine Uygulanmaz, '
            'Kanıt hücresine nedenini yazın. Yapılacak işleri boş bırakmayın, güncel yüzdeyi girin.')
    scope_note = ('Uygulanmayan işler hesaptan çıkarıldı. Tekne yüzdesi yeni iş yapılmadan '
                  'değişmiş olabilir.')

    def mark_na(self, index=3, marker='Uygulanmaz'):
        self.rows[index][2:] = [marker, *([''] * 7), self.reason, '']

    def test_na_weighted_results(self):
        self.mark_na()
        out = self.run_report()
        self.assertEqual(out['not_applicable'], [dict(pair='B02/ST-01', reason=self.reason)])
        self.assertEqual(out['not_applicable_share'], 7.5)
        self.assertIn("Uygulanmayan işler · 1 çift · toplam ağırlığın %7,50'si", render(out))
        self.assertIn(self.reason, render(out))
        for key, numbers in [('base', [100,13.64,0,11.55]), ('revised', [100,11.36,0,10.07]),
                             ('reported', [100,12.5,0,10.81]), ('accepted', [100,10,0,9.19])]:
            series = out['series'][key]
            self.assertEqual([*series['stages'].values(), series['hull']], numbers)
            self.assertEqual(series['coverage'], 100)
            self.assertEqual(series['missing'], [])
        self.assertEqual(out['comparisons']['accepted-base']['pp'], -2.36)
        self.assertEqual(out['comparisons']['accepted-revised']['pp'], -0.88)
        self.assertEqual((out['late'], out['late_unknown']), ([], []))

    def test_na_panel(self):
        self.stages = [['ST-01','Panel',20], ['ST-02','Montaj',80]]
        self.blocks[1][2] = 100
        self.mark_na()
        self.rows[1][2] = 100
        self.rows[4][2] = 50
        self.rows = [self.rows[i] for i in (0,1,3,4)]
        self.assertEqual(self.run_report()['series']['reported']['hull'], 77.78)

    def check_unresolved(self, out):
        self.assertEqual(out['not_applicable'], [])
        for series in out['series'].values():
            self.assertEqual(series['missing'], ['B02/ST-01'])
            self.assertIsNone(series['hull'])
            self.assertEqual(series['coverage'], 92.5)

    def test_na_no_reason(self):
        for reason in ('', 'TBD', '?'):
            self.mark_na()
            self.rows[3][10] = reason
            out = self.run_report()
            self.check_unresolved(out)
            self.assertIn('Uygulanmaz için neden yazılmamış', render(out))
            self.assertIn('Kanıt', ' '.join(out['warnings']))

    def test_na_conflicting_values(self):
        for index, value in [(3,40), (3,0), (8,DAY), (9,DAY)]:
            self.mark_na()
            self.rows[3][index] = value
            out = self.run_report()
            self.check_unresolved(out)
            self.assertIn('çelişki', ' '.join(out['warnings']).lower())

    def test_na_past_plan(self):
        self.mark_na()
        self.rows[3][4:8] = ['2027-01-01', '2027-01-04'] * 2
        out = self.run_report()
        self.assertEqual(out['not_applicable_share'], 7.5)
        self.assertIn('Uygulanmaz işte plan tarihi var', render(out))
        self.assertEqual((out['late'],out['late_unknown']), ([], []))

    def test_na_entire_stage(self):
        for i in (0,3):
            self.mark_na(i)
        out = self.run_report()
        self.assertIn('ST-01 Kesim · Uygulanmaz', render(out))
        self.assertEqual(out['series']['reported']['hull'], 8.33)
        self.assertEqual(out['series']['reported']['coverage'], 100)

    def test_na_all_pairs(self):
        for i in range(6):
            self.mark_na(i)
        out = self.run_report()
        for item in out['series'].values():
            self.assertIsNone(item['hull'])
            self.assertIsNone(item['coverage'])
            self.assertEqual(item['missing'], [])
        self.assertTrue(all(c['pp'] is None for c in out['comparisons'].values()))
        self.assertIn('Tüm çiftler uygulanmaz', render(out))
        self.assertNotIn('Tekne %', render(out))

    def test_na_exact_markers(self):
        for value in ('uygulanmaz', 'NOT APPLICABLE'):
            self.mark_na(marker=value)
            self.rows[3][3] = value
            self.assertEqual(self.run_report()['not_applicable_share'], 7.5)
        for value in ('N/A', '', '-', 'TBD'):
            self.mark_na(marker=value)
            self.check_unresolved(self.run_report())
        self.mark_na(marker='Uygulanmaz mı')
        with self.assertRaisesRegex(ValueError, 'Reported'):
            self.run_report()

    def test_na_missing_tonnage(self):
        self.mark_na()
        self.blocks[1][2] = ''
        out = self.run_report()
        self.assertIsNone(out['not_applicable_share'])
        self.assertNotIn('toplam ağırlığın', render(out))
        self.assertIn('Uygulanmayan işler · 1 çift', render(out))

    def test_na_unchanged_demo(self):
        out = self.run_report()
        self.assertEqual([s['hull'] for s in out['series'].values()], [14.77,12.73,13,10.75])
        self.assertEqual([out['comparisons']['accepted-'+k]['pp'] for k in ('base','revised')],
                         [-4.02,-1.98])
        self.assertEqual(out['total_tonnes'], 400)
        self.assertEqual(out['not_applicable'], [])

    def test_na_hint(self):
        self.assertNotIn(self.hint, render(self.run_report()))
        self.rows.pop()
        out = self.run_report()
        self.assertEqual(render(out).count(self.hint), 1)
        self.assertIn('B02/ST-03', out['series']['reported']['missing'])
        self.assertEqual(out['not_applicable'], [])

    def test_na_scope_warning(self):
        self.assertNotIn(self.scope_note, render(self.run_report()))
        self.mark_na()
        text = render(self.run_report())
        self.assertIn(self.scope_note, text.split('Baz plan')[0])
        self.assertNotIn(self.hint, text)

    def test_na_accepted_only(self):
        self.rows[3][3] = 'Uygulanmaz'
        with self.assertRaisesRegex(ValueError, 'B02/ST-01 Accepted'):
            self.run_report()

    def test_na_missing_applicable_pairs(self):
        self.mark_na()
        self.rows.pop(0)
        out = self.run_report()
        self.assertIn('ST-01 · 1 blok, tümü', render(out))
        self.assertEqual(out['series']['reported']['missing'], ['B01/ST-01'])
        self.assertEqual(out['comparisons']['accepted-base']['coverage'], 97.3)

    def test_na_list_wrap(self):
        for i in range(6):
            self.mark_na(i)
            self.rows[i][10] = self.reason * 12
        section = render(self.run_report()).split('\nUygulanmayan işler\n')[1]
        self.assertLessEqual(max(map(len,section.splitlines())),110)
        self.assertEqual(section.count('ST-01'),1)

    def test_na_unverified_deadline(self):
        for start, end, revision, unknown in [
            ('2027-01-01','2027-01-04','','base'), ('','2027-01-20','',''),
            ('','','',''), ('','2027-01-04','2027-01-20',''),
            ('01.01.2027','2027-01-04','','base'), ('','2027-01-04','bad','revised'),
            ('',DAY,'','')]:
            self.mark_na()
            self.rows[3][4:8] = [start,end,'2027-01-02' if revision else '',revision]
            self.rows[3][10] = ''
            o = self.run_report()
            self.check_unresolved(o)
            self.assertEqual([i['source'] for i in o['late_unknown']], [unknown] if unknown else [])
            if unknown:
                self.assertIn('Uygulanmaz kaydı doğrulanmadı',render(o))
                self.assertNotIn('Mevcut verilerde tespit edilmedi.',render(o))
            if '.' in start:
                self.assertIn('YYYY-MM-DD',render(o))

    def test_na_conflict_deadline(self):
        for accepted in ['-', 'N/A', 'TBD', 0, 40, 'bad', '']:
            self.mark_na()
            self.rows[3][3] = accepted
            self.rows[3][4:6] = ['2027-01-01','2027-01-04']
            if accepted == '':
                self.rows[3][8] = '2027-01-02'
            o = self.run_report()
            valid = accepted in ('-', 'N/A', 'TBD')
            self.assertEqual(bool(o['late_unknown']), not valid)
            self.assertEqual(o['not_applicable_share'],7.5 if valid else 0)
            self.assertEqual('çelişki' in render(o), not valid)

    def test_finish_below_full(self):
        self.rows[3][9] = '2027-01-05'
        o = self.run_report()
        self.assertIn('Gerçek bitiş var, bildirilen %100 değil',render(o))
        self.assertEqual(o['series']['reported']['hull'],13)

    def test_previous(self):
        from tools.block_progress import compare
        now = self.run_report()
        old = dict(self.run_report(), date='2027-01-01')
        old['series']['reported']['hull'] = 10
        self.assertEqual(compare(now,old)['reported'],3)
        for change in [dict(date=DAY),dict(hull='OTHER'),dict(date='bad')]:
            with self.assertRaises(ValueError):
                compare(now,dict(old,**change))
        old['stage_weights']['ST-01']=20
        self.assertTrue(compare(now,old)['scope_changed'])
        del old['stage_weights']
        old['series']['accepted']['hull']=None
        self.assertIsNone(compare(now,old)['accepted'])
        self.assertTrue(compare(now,old)['weights_unknown'])

    def test_previous_utf8_and_scope(self):
        from test_orders import run_readonly
        current=self.run_report()
        old=self.root/'old.json'
        current['date']='2027-01-01'
        current['series']['reported']['hull']=10
        current['total_tonnes']=300
        del current['stage_weights']
        old.write_text(json.dumps(current),encoding='utf-8')
        proc=run_readonly(self.root,'block_progress.py',self.root,'--previous',old)
        self.assertEqual(proc.returncode,0,proc.stderr)
        for phrase in ('+3,00 yüzde puan','Kapsam değişti','ağırlık değişimi denetlenemedi'):
            self.assertIn(phrase,proc.stdout)
        old.write_text('[]',encoding='utf-8')
        self.assertNotEqual(run_readonly(self.root,'block_progress.py',self.root,'--previous',old).returncode,0)

    def test_block_mass_scope(self):
        from tools.block_progress import compare
        old = self.run_report() | {'date':'2027-01-01'}
        self.assertFalse(compare(self.run_report(), old)['scope_changed'])
        self.blocks[0][2], self.blocks[1][2] = 300, 100
        now = self.run_report()
        delta = compare(now, old)
        self.assertEqual(delta['reported'], 18)
        self.assertTrue(delta['scope_changed'])
        self.assertEqual(now['block_tonnes'], {'B01':300, 'B02':100})
        self.assertIn('Kapsam değişti', render(now | {'previous':delta}))

    def test_replaced_block(self):
        from tools.block_progress import compare
        old = self.run_report() | {'date':'2027-01-01'}
        self.blocks[1][0] = 'B03'
        for row in self.rows[3:]:
            row[0] = 'B03'
        self.assertTrue(compare(self.run_report(),old)['scope_changed'])

    def test_legacy_block_mass(self):
        from tools.block_progress import compare
        now = self.run_report()
        old = now | {'date':'2027-01-01'}
        old.pop('block_tonnes',None)
        diff = compare(now,old)
        self.assertFalse(diff['scope_changed'])
        self.assertIn('blok tonajı değişimi denetlenemedi',render(now | {'previous':diff}))

    def test_unplanned_work(self):
        for row in self.rows:
            row[4:8]=['']*4
        out=self.run_report()
        self.assertIn('Plan tarihi yok, gecikme kontrol edilemedi · 5 iş',render(out))
        self.assertNotIn('tespit edilmedi',render(out))
        self.assertEqual(out['unplanned'],{'ST-01':1,'ST-02':2,'ST-03':2})
        self.rows[-1][2:4]=['Uygulanmaz','Uygulanmaz']
        self.rows[-1][10]='NB-DEMO'
        self.assertEqual(self.run_report()['unplanned']['ST-03'],1)

    def test_stage_unplanned(self):
        for row in self.rows[1::3]:
            row[4:8]=['']*4
        self.assertEqual(self.run_report()['unplanned'],{'ST-02':2})
        for row in self.rows[1::3]:
            row[2]=100
        self.assertFalse(self.run_report()['unplanned'])

    def test_common_delta(self):
        from tools.block_progress import compare
        self.rows[-1][2]=''
        self.rows[1][2]=40
        old=self.run_report(report='2027-01-05')
        self.rows[1][2]=50
        now=self.run_report()
        delta=compare(now,old)
        self.assertIsNone(delta['reported'])
        self.assertEqual(delta['accepted'],0)
        self.assertEqual(delta['common']['reported']['coverage'],77.5)
        self.assertEqual(delta['common']['reported']['pp'],1.94)
        text=render(now|{'previous':delta})
        for token in ('Ortak kapsamda fark','+1,94 yüzde puan','%77,50'):
            self.assertIn(token,text)
        old.pop('pair_values')
        self.assertIn('fark hesaplanamadı',render(now|{'previous':compare(now,old)}))

    def test_common_known_mass(self):
        from tools.block_progress import compare
        old=self.run_report(report='2027-01-05')
        self.blocks[1][2]=''
        self.rows[1][3]=50
        now=self.run_report()
        delta=compare(now,old)
        self.assertEqual(delta['common']['accepted']['pp'],6)
        self.assertIsNone(delta['common']['accepted']['coverage'])
        self.assertIn('yalnız tonajı bilinen bloklar',render(now|{'previous':delta}).split('Tonajı bilinen')[0])

    def test_actual_groups(self):
        self.blocks=[[f'B{i:03}','','1',''] for i in range(200)]
        self.stages=[[f'S{i}','Demo',w] for i,w in enumerate([10]*6+[40])]
        self.rows=[[b,s,100,'','','','','','','','',DAY] for b,*_ in self.blocks for s,*_ in self.stages]
        out=self.run_report()
        self.assertEqual(len(out['warnings']),2800)
        grouped=[line for line in render(out).splitlines() if 'gerçek başlangıç yok' in line or 'gerçek bitiş yok' in line]
        self.assertEqual(len(grouped),14)
        self.assertTrue(all('200' in line for line in grouped))

    def test_no_common_data(self):
        from tools.block_progress import compare
        for row in self.rows:
            row[2]=''
        old=self.run_report(report='2027-01-05')
        self.rows[0][2]=0
        now=self.run_report()
        delta=compare(now,old)
        self.assertNotIn('reported',delta['common'])
        self.assertIn('fark hesaplanamadı',render(now|{'previous':delta}))
