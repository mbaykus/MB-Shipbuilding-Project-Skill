import sys
import unittest
from tools.build_universal import ROOT, SKILL, build

sys.path.insert(0, str(SKILL))
from module_checks import check_value, visible_actions


class ModuleChecks(unittest.TestCase):
    def test_hidden_critical(self):
        rows = [{"module": "04", "critical": True, "safe_impact": "Pump delays trials",
                 "price": 1000, "safe_summary": "PO details"},
                {"module": "12", "safe_summary": "Budget review"},
                {"module": "07", "safe_summary": "Check paint batch"}]
        self.assertEqual(list(visible_actions(rows, {"04", "12"})),
                         ["Pump delays trials", "Check paint batch"])
        self.assertEqual(len(list(visible_actions(rows))), 3)
        self.assertEqual(rows[0]["price"], 1000)

    def test_measurements(self):
        for value in ("0", "63.5", "100"):
            self.assertEqual(check_value({"type": "percent"}, value, "%"), "ok")
        for value in ("-1", "105", "NaN", "1,200", "inf"):
            self.assertNotEqual(check_value({"type": "percent"}, value, "%"), "ok")
        self.assertEqual(check_value({"type": "number", "unit": "°C"}, "5", "°F"), "unit")
        self.assertEqual(check_value({"type": "money", "unit": "EUR"}, "10", "USD"), "unit")
        self.assertEqual(check_value({"type": "date"}, "2027-02-29"), "date")
        self.assertEqual(check_value({"type": "document"}, "A-17"), "locator")

    def test_fields(self):
        spec = {"type": "choice", "choices": ["Bekliyor", "İşlemde", "Tamamlandı"]}
        self.assertEqual(check_value(spec, "Bekliyor"), "ok")
        self.assertEqual(check_value(spec, "Bitti"), "choice")
        self.assertEqual(check_value(spec, "TBD"), "unknown")
        self.assertEqual(check_value(dict(spec, required=True), ""), "missing")
        self.assertEqual(check_value(spec, "N/A"), "reason")
        self.assertEqual(check_value(dict(spec, state="archived"), "Bekliyor"), "inactive")
        self.assertEqual(check_value({"type": "text"}, "0042"), "ok")

    def test_package(self):
        ref = (SKILL / "references/modules-fields.md").read_text(encoding="utf-8")
        self.assertIn(ref.strip(), build())
        core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/USER-GUIDE.md").read_text(encoding="utf-8")
        for req in ("modules", "modules hide", "modules show", "modules focus",
                    "fields", "fields add", "fields set", "fields check",
                    "fields archive", "fields restore"):
            self.assertIn(f"`mb {req}`", core)
            self.assertIn(f"| `mb {req}` |", ref)
            self.assertGreaterEqual(guide.count(f"| `mb {req}` |"), 2)
