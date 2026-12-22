import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from tools.demo import create
from tools.build_universal import ROOT


class Demo(unittest.TestCase):
    def test_demo(self):
        with TemporaryDirectory() as tmp:
            folder=Path(tmp)/'NB-DEMO'
            a,b=create(folder)
            self.assertEqual(len(list(folder.glob('*.md'))),14)
            self.assertEqual(a['reviews'][0]['attention_ids'],['COT-0001','ITP-0001','NCR-0001'])
            self.assertEqual(b['reviews'][0]['attention_ids'],['TR-0003'])
            with self.assertRaises(FileExistsError):
                create(folder)

    def test_guidance(self):
        for name in ['SECURITY.md','CONTRIBUTING.md','.github/pull_request_template.md']:
            self.assertTrue((ROOT/name).is_file())
        workflow=(ROOT/'.github/workflows/checks.yml').read_text()
        for check in ['contents: read','unittest discover','git diff --exit-code','tools/demo.py']:
            self.assertIn(check,workflow)
