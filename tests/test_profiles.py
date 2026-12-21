import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/mb-shipbuilding-project-skill"))
from preview import ROOT, preview


class Profiles(unittest.TestCase):
    def test_catalog(self):
        catalog = (ROOT / "README.md").read_text(encoding="utf-8")
        for number in range(1, 19):
            code = f"{number:02}"
            self.assertEqual(len(preview([code])), 6)
            self.assertIn(next(ROOT.glob(code + "-*.md")).name, catalog)

    def test_overlap(self):
        rows = preview(["10", "11", "10"])
        self.assertEqual(len(rows), 11)
        self.assertEqual([ids for ids in rows.values() if len(ids) > 1], [["10", "11"]])

    def test_unknown(self):
        for choices in ([], ["99"], ["01", "../"]):
            with self.assertRaises(ValueError):
                preview(choices)

    def test_custom(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "X-barge.md"
            content = (ROOT / "18-custom.md").read_bytes()
            path.write_bytes(content)
            self.assertEqual(len(preview(["15"], [path])), 12)
            self.assertEqual(path.read_bytes(), content)
            path.write_bytes(content.split(b"| DOC |")[0])
            with self.assertRaises(ValueError):
                preview([], [path])
