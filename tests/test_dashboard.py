import unittest
from tools.dashboard import read, report, dashboard, excel
from tools.build_universal import ROOT


class Dashboard(unittest.TestCase):
    def setUp(self):
        folder = ROOT/'templates/planning'
        self.n = read(folder/'Schedule-Example.json')
        self.q = read(folder/'Progress-Example.json')

    def test_scope_and_filter(self):
        page = dashboard(*report(self.n,self.q,True)).decode()
        self.assertIn('B12',page)
        self.assertIn('2027-01-21',page)
        self.assertNotIn('WP-20',page)
        self.assertIn('◆',page)

    def test_separation(self):
        for key in ('baseline','hull','cutoff'):
            with self.assertRaises(ValueError):
                report(self.n,dict(self.q,**{key:'2028-02-01'}))

    def test_text(self):
        self.n['items'][0]['title'] = '<script>alert(1)</script>'
        self.assertNotIn(b'<script>',dashboard(*report(self.n)))

    def test_excel(self):
        from io import BytesIO
        from zipfile import ZipFile
        self.n['items'][0]['title'] = '=1+1'
        try:
            data = excel(*report(self.n))
        except ImportError:
            self.skipTest('Optional XlsxWriter missing')
        with ZipFile(BytesIO(data)) as book:
            self.assertNotIn(b'<f>',book.read('xl/worksheets/sheet2.xml'))
