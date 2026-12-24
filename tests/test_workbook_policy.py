from io import BytesIO
from unittest import TestCase
from zipfile import ZipFile

from tools.document_control import outstanding, read_rows, report
from tools.wbs import from_excel


def fixture(epoch=1, row='r="6"', address='G6', extra=None, mode='Internal'):
    book = BytesIO()
    names = ['Register', 'Transmittals', 'Requirements', 'WBS']
    sheets = ''.join(f'<sheet name="{n}" r:id="{n}"/>' for n in names)
    links = ''.join(f'<Relationship Id="{n}" Type="urn:test/worksheet" TargetMode="{mode}" '
                    f'Target="worksheets/{n}.xml"/>' for n in names)
    serial = 44932 if epoch else 46394
    with ZipFile(book, 'w') as z:
        z.writestr('xl/workbook.xml', f'<workbook xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><workbookPr date1904="{epoch}"/><sheets>{sheets}</sheets></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels', f'<Relationships>{links}</Relationships>')
        for name in names:
            data = '' if name != 'Transmittals' else (
                f'<row {row}><c r="{address}"><v>{serial}</v></c><c r="H6"><v>{serial}</v></c></row>')
            z.writestr(f'xl/worksheets/{name}.xml', f'<worksheet><sheetData>{data}</sheetData></worksheet>')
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
