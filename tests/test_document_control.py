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
