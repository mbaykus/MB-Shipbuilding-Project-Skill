from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

from tools.data_sources import workbook
from tools.excel import form
from tools.document_control import outstanding, read_rows, report
from tools.wbs import from_excel


def fixture(epoch=1, row='r="6"', address='G6', extra=None, mode='Internal',
            state='visible', name='Transmittals'):
    book = BytesIO()
    names = ['Register', name, 'Requirements', 'WBS']
    sheets = ''.join(f'<sheet name="{n}" r:id="{n}" state="{state if n == name else "visible"}"/>' for n in names)
    links = ''.join(f'<Relationship Id="{n}" Type="urn:test/worksheet" TargetMode="{mode}" '
                    f'Target="worksheets/{n}.xml"/>' for n in names)
    serial = 44932 if epoch else 46394
    with ZipFile(book, 'w') as z:
        z.writestr('xl/workbook.xml', f'<workbook xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><workbookPr date1904="{epoch}"/><sheets>{sheets}</sheets></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels', f'<Relationships>{links}</Relationships>')
        for item in names:
            data = '' if item != name else (
                f'<row {row}><c r="{address}"><v>{serial}</v></c><c r="H{address[1:]}"><v>{serial}</v></c></row>')
            z.writestr(f'xl/worksheets/{item}.xml', f'<worksheet><sheetData>{data}</sheetData></worksheet>')
        if extra:
            z.writestr(extra, '')
    return book


class WorkbookPolicy(TestCase):
    def test_deadline_and_reply(self):
        for epoch in (1, 0):
            rows = read_rows(fixture(epoch), 'Transmittals')
            for day, state in [('06', 'Upcoming'), ('07', 'Due today'), ('08', 'Overdue')]:
                action = outstanding(rows, '2027-01-' + day)[0]
                self.assertEqual(action['timing'], state)
                self.assertEqual(action['replied'], day != '06')

    def test_report(self):
        result = report(fixture(), 'NB-DEMO', as_of='2027-01-06')
        self.assertEqual(result['actions'][0]['timing'], 'Upcoming')

    def test_input_errors(self):
        for opts in [dict(row=''), dict(address='!'), dict(address='G7'), dict(address='H6'),
                     dict(mode='External'), dict(epoch=2), dict(extra='xl/macrosheets/a.xml'),
                     dict(extra='xl/vbaProject.bin')]:
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                read_rows(fixture(**opts), 'Transmittals')

    def test_wbs_archive_policy(self):
        with self.assertRaisesRegex(ValueError, 'unsupported workbook'):
            from_excel(fixture(extra='xl/vbaProject.bin'), 'NB-DEMO')

    def test_selected_sheet_visibility(self):
        for state in ('hidden', 'veryHidden'):
            with self.subTest(state=state):
                book = fixture(state=state)
                self.assertEqual(read_rows(book, 'Register'), [])
                with self.assertRaisesRegex(ValueError, 'visible'):
                    read_rows(book, 'Transmittals')
                with self.assertRaisesRegex(ValueError, 'visible'):
                    self.preview(book)
                with self.assertRaisesRegex(ValueError, 'hidden|visible'):
                    form.read_workbook(fixture(name='Form', state=state))

    def preview(self, book):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'NB-DEMO.xlsx'
            path.write_bytes(book.getvalue())
            return workbook(path, {'Transmittals'})

    def test_strict_row_index(self):
        # The first physical row can look valid if the reader invents index 1.
        for row, addr in [('', 'G1'), ('r="01"', 'G1'), ('r="100001"', 'G100001'),
                          ('r="6"', 'G7')]:
            for reader in ('mdr', 'source', 'intake'):
                with self.subTest(row=row, addr=addr, reader=reader), self.assertRaisesRegex(
                        ValueError, 'row|A1'):
                    if reader == 'mdr':
                        read_rows(fixture(row=row, address=addr), 'Transmittals')
                    elif reader == 'source':
                        self.preview(fixture(row=row, address=addr))
                    else:
                        form.read_workbook(fixture(name='Form', row=row, address=addr))

    def test_sparse_last_row(self):
        book = fixture(row='r="100000"', address='G100000')
        self.assertEqual(read_rows(book, 'Transmittals')[0]['G'], '44932')
        sheets, epoch = self.preview(book)
        self.assertTrue(epoch)
        self.assertEqual(sheets['Transmittals'][100000]['G'], '44932')
