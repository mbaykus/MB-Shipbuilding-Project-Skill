import unittest
from tools import wbs


class Work(unittest.TestCase):
    def setUp(self):
        self.root = dict(Hull='NB-026',Code='01',Title='Engine room')
        self.part = dict(self.root,Code='01.01',Parent='01',Title='Cooling')
        self.rows = [self.root,self.part]

    def test_tree(self):
        self.assertEqual(len(wbs.validate(self.rows,'NB-026')),2)
        for change in (dict(Code='01'),dict(Parent='X'),dict(Parent='01.01'),dict(Hull='OLD')):
            with self.assertRaises(ValueError):
                wbs.validate([self.root,dict(self.part,**change)],'NB-026')

    def test_areas(self):
        self.part.update(Block='B12',Zone='Z1',Space='ER')
        self.assertEqual(wbs.select(self.rows,Block=['B11','b12'],Space=['ER']),[self.part])

    def test_system(self):
        self.part.update(Subsystem='LT')
        with self.assertRaises(ValueError):
            wbs.validate(self.rows,'NB-026')
        self.part.update(System='SW')
        wbs.validate(self.rows,'NB-026')

    def test_tag(self):
        self.part.update(Tag='P-001',System='SW')
        self.root.update(Tag='p-001',System='FW')
        with self.assertRaises(ValueError):
            wbs.validate(self.rows,'NB-026')

    def test_package(self):
        self.part.update(Package='WP1',Discipline='Pipe',Status='Closed')
        with self.assertRaises(ValueError):
            wbs.validate(self.rows,'NB-026')
        self.part.update(Evidence='QC-01')
        wbs.validate(self.rows,'NB-026')

    def test_links(self):
        self.root.update(Package='W1',Discipline='Steel')
        self.part.update(Package='W2',Discipline='Pipe',Predecessors='W1')
        self.assertEqual(wbs.blockers(self.rows,'W2'),['w1'])
        self.root.update(Predecessors='W2')
        with self.assertRaises(ValueError):
            wbs.validate(self.rows,'NB-026')

    def test_yard(self):
        self.root.update(YardCode='Y1')
        self.part.update(YardCode='y1')
        with self.assertRaises(ValueError):
            wbs.validate(self.rows,'NB-026')

    def test_workbook(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from tools.document_control import read_rows
        path=Path(wbs.__file__).resolve().parents[1]/'templates/wbs/MB-WBS.xlsx'
        with self.assertRaises(ValueError):
            wbs.from_excel(path,'NB-026')
        rows=read_rows(path,'Example',first=5)
        self.assertEqual(list(rows[0].values()),wbs.FIELDS)
        self.assertEqual(rows[2]['B'],'W01.10')
        with TemporaryDirectory() as tmp:
            dest=Path(tmp)/'wbs.json'
            self.assertEqual(wbs.publish(dest,self.rows),'created')
            self.assertEqual(wbs.publish(dest,self.rows),'unchanged')
            with self.assertRaises(FileExistsError):
                wbs.publish(dest,[self.root])
