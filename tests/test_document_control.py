import tempfile
import unittest
from pathlib import Path
from tools.create_project import folders
from tools.build_universal import build


class Filing(unittest.TestCase):
    def test_folder_preview_and_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folders(root)
            self.assertEqual(list(root.iterdir()), [])
            path = '02-Engineering/General-Arrangement'
            folders(root, [path], True)
            self.assertEqual(folders(root, [path], True)[root/path], 'existing')
            for bad in ['../x', '/tmp', 'bad']:
                with self.assertRaises(ValueError):
                    folders(root, ['90-Inbox', bad], True)
            self.assertFalse((root/'90-Inbox').exists())
            (root/'90-Inbox').symlink_to(root)
            with self.assertRaises(ValueError):
                folders(root, apply=True)

    def test_portable_routes(self):
        text = build()
        for name in ('folders', 'organize', 'find', 'check', 'apply'):
            self.assertIn('`mb docs ' + name + '`', text)
        self.assertIn('=== templates/project-structure/FOLDER-STRUCTURE.md ===', text)

    def test_duplicates(self):
        from tools.document_control import duplicates, scan
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d/'old').mkdir()
            for name, data in [('old/a','1'), ('a','2'), ('b','2')]:
                (d/name).write_text(data)
            (d/'link').symlink_to(d/'a')
            result = duplicates(dict(scan(d)))
            self.assertEqual(result['identical'], [['a','b']])
            self.assertEqual(result['name_conflicts'], [['a','old/a']])
            self.assertEqual(result['skipped_links_or_special'], ['link'])

    def test_register(self):
        import zipfile
        import xml.etree.ElementTree as ET
        from tools.build_universal import ROOT
        with zipfile.ZipFile(ROOT/'templates/project-structure/Master-Document-Register.xlsx') as z:
            book = ET.fromstring(z.read('xl/workbook.xml'))
            self.assertEqual([s.get('name') for s in book.findall('.//{*}sheet')],
                             ['Overview','Register','File History','Transmittals','Requirements','Relationships','Checks','Example'])
            self.assertEqual(len(ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}f')), 6)
            self.assertEqual(len(ET.fromstring(z.read('xl/tables/table1.xml')).findall('.//{*}tableColumn')), 29)
