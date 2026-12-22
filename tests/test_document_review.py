"""Check the portable instructions, register routing and worked examples."""
from datetime import date
import re
import unittest
from tools.build_universal import ROOT, SKILL, build


class DocumentReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref = (SKILL / "references/document-review.md").read_text(encoding="utf-8")
        cls.core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        cls.guide = (ROOT / "docs/USER-GUIDE.md").read_text(encoding="utf-8").split(
            '<a id="document-review"></a>')[1]

    def test_routes(self):
        self.assertIn("(references/document-review.md)", self.core)
        self.assertEqual(build().count(self.ref.strip()), 1)
        for suffix in ("", " review", " compare", " apply"):
            command = f"`mb docs{suffix}`"
            self.assertIn(command, self.core)
            for text in (self.ref, self.guide):
                self.assertEqual(text.count("| " + command + " |"), 2)

    def test_registers(self):
        actual = re.findall(r"^\| (\d\d) \|", self.ref, re.M)
        masters = sorted(p.name[:2] for p in (ROOT / "templates/nb-tracker").glob("??-*.md"))
        self.assertEqual(actual, masters)
        self.assertEqual(len(set(actual)), 14)

    def test_review_boundaries(self):
        for rule in ("Order of Precedence", "both sides", "partial text",
                     "explicit selection", "Pause stale", "Skip unchanged retries",
                     "Silence is not an exclusion", "without a tracker",
                     "açık seçim", "Yazma yetkisi yoksa taslak", "Okunamadı"):
            self.assertIn(rule, self.ref)

    def test_schedule_example(self):
        for row in self.guide.splitlines():
            if "MS-09" in row:
                contract, baseline, forecast = map(date.fromisoformat,
                    re.findall(r"\d{4}-\d\d-\d\d", row))
                for dt in (contract, baseline):
                    self.assertRegex(row, rf"\b{(forecast-dt).days} (calendar|after|takvim)")
        self.assertEqual(self.guide.count("MS-09"), 4)

    def test_pump_example(self):
        rows = [r for r in self.guide.splitlines() if "DOC-007" in r and "m³/h" in r]
        self.assertEqual(len(rows), 2)
        for row in rows:
            spec, order, difference = map(int, re.findall(r"(\d+) m³/h", row))
            self.assertEqual(spec - order, difference)
            pct = 100 * difference / spec
            self.assertTrue(f"{pct:g}%" in row or f"%{pct:g}" in row)
            self.assertIn("30 m", row)
