import json
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from tools import create_sister_ship as ship


class Reuse(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ship.ROOT/'templates/project-reuse/Example.json').read_text())

    def test_standard(self):
        self.assertEqual(ship.standard(self.data)['revision'], '1.0')
        for key in ['prices','actuals','permissions','personal']:
            with self.assertRaises(ValueError):
                ship.standard({**self.data,'definitions':{key:['A']}})

    def test_separation(self):
        with TemporaryDirectory() as d:
            root=Path(d).resolve()
            (root/'NB-025').mkdir()
            (root/'NB-025/private').write_text('SECRET')
            args=(self.data,'NB-025','NB-026',['folders','milestones'])
            plan=ship.plan(*args)
            self.assertNotIn('equipment',plan['pending'])
            with self.assertRaises(ValueError):
                ship.create(root,*args,{})
            dest=ship.create(root,*args,plan)
            self.assertTrue((dest/'02-Engineering').is_dir())
            for f in dest.rglob('*'):
                if f.is_file():
                    self.assertNotIn('SECRET',f.read_text())
            with self.assertRaises(FileExistsError):
                ship.create(root,*args,plan)
            with self.assertRaises(ValueError):
                ship.plan(self.data,'A','a',['folders'])

    def test_compare(self):
        from tools.reuse import compare
        self.assertEqual(compare({'ME':'A','flag':'TR'}, {'ME':'B'}),{'ME':'changed','flag':'verify'})

    def test_days(self):
        from tools.reuse import durations
        self.assertEqual(durations([('2027-01-01','2027-01-04')],holidays=['2027-01-01']),[1])

    def test_lesson(self):
        from tools.reuse import preventive_checks
        row=dict(tag='ME',check='alignment',basis='QA',approved_for_reuse=True)
        self.assertEqual(preventive_checks([row,row,dict(row,check='private',approved_for_reuse=False)],['ME']),[('ME','alignment')])

    def test_common(self):
        from tools.reuse import affected_hulls
        link=dict(hull='B',document='GA',revision='4',accessible=True)
        self.assertEqual(affected_hulls([link,dict(link,hull='C',accessible=False)],'GA','5'),['B'])
