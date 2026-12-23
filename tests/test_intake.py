import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from tools.build_universal import ROOT, SKILL, build

sys.path.insert(0, str(SKILL))
import intake

BLANK = ROOT / "templates/intake/MB-Form.xlsx"
EXAMPLE = BLANK.with_name("MB-Ornek.xlsx")


class Intake(unittest.TestCase):
    def test_workbooks(self):
        demo, answers, events, errors = intake.read_workbook(BLANK)
        self.assertEqual((demo, len(answers), events, errors), (False, 20, [], []))
        self.assertEqual({v[0] for v in answers.values()}, {"pending"})
        plan, _ = intake.preview(EXAMPLE)
        self.assertIn("DEMO: preview only", plan["issues"])
        self.assertEqual(len(plan["events"]), 5)
        self.assertNotIn("value", plan["fields"]["P0-03"])
        self.assertEqual(plan["events"][2]["mode"], "Faaliyet")

    def test_excel_dates(self):
        self.assertEqual(intake.excel_date("61"), "1900-03-01")
        self.assertEqual(intake.excel_date("0", True), "1904-01-01")
        for value in ("60", "2027-02-29", "1/2/2027"):
            with self.assertRaises(ValueError):
                intake.excel_date(value)

    def test_partial(self):
        rows = {"Form": {5: dict(A="P0-03", C="Piping"), 6: dict(A="P0-03"),
                         7: dict(A="P1-05", D="Uygulanmaz")},
                "Olaylar": {5: dict(A="FAT", B="Faaliyet"), 6: dict(A="fat", B="Faaliyet")}}
        _, fields, events, issues = intake.parse_rows(rows)
        self.assertIn("missing P0-01", issues)
        self.assertTrue(any("duplicate" in s for s in issues))
        self.assertEqual(fields["P0-03"][0], "reported")
        self.assertEqual(fields["P1-05"][0], "invalid")
        self.assertEqual([r["status"] for r in events], ["ambiguous"] * 2)

    def test_milestone_conflict(self):
        with TemporaryDirectory() as tmp:
            tracker = Path(tmp)
            row = ["MS-0001", "FAT", "", "2027-02-01"] + [""] * 10
            (tracker / "01-milestones.md").write_text("| " + " | ".join(row) + " |")
            events = [dict(status="review", event="FAT", mode="Kilometre taşı",
                           baseline="2027-03-01")]
            intake.compare_events(events, tracker)
            self.assertEqual(events[0]["status"], "conflict")

            (tracker / "01-milestones.md").write_text("|" + "|".join(row) + "|")
            events[0]["status"]="review"
            intake.compare_events(events,tracker)
            self.assertEqual(events[0]["status"],"conflict")

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tracker = Path(temp.name)
        self.charter = self.tracker / intake.CHARTER
        template = (ROOT / "templates/nb-tracker" / intake.CHARTER).read_text(encoding="utf-8")
        self.charter.write_text(template.replace("Hull ID and yard |  |", "Hull ID and yard | T-12 |"),
                                encoding="utf-8")
        self.args = (BLANK, self.tracker, "T-12")
        self.data = intake.read_workbook(BLANK)
        for key, value in {"P0-01": "T-12", "P0-04": "Onayla düzenleme",
                           "P1-04": "Türkiye", "P1-05": "Türk Loydu"}.items():
            self.data[1][key] = ("reported", value, "Source A", self.data[1][key][3])

    def test_resume(self):
        with patch.object(intake, "read_workbook", return_value=self.data):
            plan, old = intake.preview(*self.args)
            self.assertEqual(intake.apply(*self.args, plan["snapshot"], ["P1-04"]*2, "QA"), ["P1-04"])
            with self.assertRaises(ValueError):
                intake.apply(*self.args, plan["snapshot"], ["P1-05"], "QA")
            plan, current = intake.preview(*self.args)
            self.assertEqual(plan["fields"]["P1-04"]["state"], "unchanged")
            self.assertEqual(plan["fields"]["P1-05"]["state"], "new")
            self.assertEqual(intake.apply(*self.args, plan["snapshot"], ["P1-04"], "QA"), [])
            self.assertEqual(self.charter.read_text(encoding="utf-8"), current)
            intake.apply(*self.args, plan["snapshot"], ["P1-05"], "QA")
            self.assertIn("P1-04=Türkiye · P1-05=Türk Loydu", self.charter.read_text(encoding="utf-8"))

    def test_wrong_hull_and_mixed_selection(self):
        with patch.object(intake, "read_workbook", return_value=self.data):
            with self.assertRaises(ValueError):
                intake.preview(BLANK, self.tracker, "OTHER")
            plan, old = intake.preview(*self.args)
            with self.assertRaises(ValueError):
                intake.apply(*self.args, plan["snapshot"], ["P1-04", "P1-06"], "QA")
            self.assertEqual(old, self.charter.read_text(encoding="utf-8"))

    def test_changed_input(self):
        with patch.object(intake, "read_workbook", return_value=self.data):
            plan, old = intake.preview(*self.args)
            self.data[1]["P1-04"] = ("reported", "Other", "Source B", "Form!C12")
            with self.assertRaises(ValueError):
                intake.apply(*self.args, plan["snapshot"], ["P1-04"], "QA")
            self.assertEqual(old, self.charter.read_text(encoding="utf-8"))

    def test_memory_mismatch(self):
        folder = self.tracker / "memory"
        folder.mkdir()
        (folder / "PROJECT_STATUS.md").write_text("Hull ID / Tekne no. = OTHER")
        with patch.object(intake, "read_workbook", return_value=self.data):
            with self.assertRaises(ValueError):
                intake.preview(*self.args)

    def test_draft_restriction(self):
        self.data[1]["P0-04"] = ("reported", "Yalnız taslak", "", "Form!C8")
        with patch.object(intake, "read_workbook", return_value=self.data):
            plan, old = intake.preview(*self.args)
            with self.assertRaises(ValueError):
                intake.apply(*self.args, plan["snapshot"], ["P1-04"], "QA")
            self.assertEqual(old, self.charter.read_text(encoding="utf-8"))

    def test_portable(self):
        ref = (SKILL / "references/intake.md").read_text(encoding="utf-8")
        self.assertIn(ref.strip(), build())
        guide = (ROOT / "docs/USER-GUIDE.md").read_text(encoding="utf-8")
        for name in ("preview", "apply", "resume"):
            self.assertIn(f"| `mb intake {name}` |", ref)
            self.assertEqual(guide.count(f"| `mb intake {name}` |"), 2)
