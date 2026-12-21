import json
import re
import unittest
from tools.build_universal import ROOT, SKILL


class BilingualDocs(unittest.TestCase):
    def test_home(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"(?m)^#+ REV-\d")
        self.assertLess(text.index("Download the skill"), text.index("Skill dosyasını indir"))
        self.assertLess(text.index("Which inspections"), text.index("Hangi muayeneler"))

    def test_guides(self):
        for left, right in (("USER-GUIDE", "KULLANIM-KILAVUZU"), ("FAQ", "SSS")):
            a, b = [(ROOT / "docs" / (name + ".md")).read_text(encoding="utf-8")
                    for name in (left, right)]
            self.assertEqual(a, b)
        numbers = re.findall(r"^### (\d+)\.", a, re.M)
        self.assertTrue(numbers)
        self.assertEqual(numbers, [str(i) for i in range(1, len(numbers)//2 + 1) for _ in range(2)])

    def test_profiles(self):
        translations = json.loads((SKILL / "preview-tr.json").read_text(encoding="utf-8"))
        for path in (SKILL / "vessel-profiles").glob("[0-9]*.md"):
            rows = re.findall(r"^\| [A-Z]+ \| \d+ \| (.+?)<br>(.+?) \|$",
                              path.read_text(encoding="utf-8"), re.M)
            self.assertEqual(len(rows), 6)
            for en, tr in rows:
                self.assertEqual(translations[en], tr)
