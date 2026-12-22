import unittest
from tools.build_universal import ROOT, SKILL, build


class WeeklyPlan(unittest.TestCase):
    def test_single_blank_plan(self):
        path = "templates/weekly/HAFTALIK-PLAN.md"
        plan = (ROOT / path).read_text(encoding="utf-8").strip()
        self.assertIn("=== " + path + " ===\n" + plan, build())
        self.assertIn("Hull / Tekne** — TBD", plan)
        rows = [line.strip("|").split("|") for line in plan.splitlines()
                if line.startswith("|")]
        self.assertEqual([len(row) for row in rows], [10, 10, 10, 6, 6, 6])
        for row in (rows[2], rows[5]):
            self.assertFalse(any(cell.strip() for cell in row))
        self.assertFalse(list((ROOT / "templates").rglob("*daily*")))

    def test_command_coverage(self):
        core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/weekly-planning.md", core)
        ref = (SKILL / "references/weekly-planning.md").read_text(encoding="utf-8")
        self.assertIn(ref.strip(), build())
        for name in ("KULLANIM-KILAVUZU.md", "USER-GUIDE.md"):
            guide = (ROOT / "docs" / name).read_text(encoding="utf-8")
            for command in ("weekly-plan", "daily", "today", "tomorrow", "overdue",
                            "waiting", "follow-up", "blockers", "lookahead 14",
                            "missing", "my-tasks", "daily-update", "end-day", "weekly"):
                with self.subTest(guide=name, command=command):
                    self.assertIn("`mb " + command + "`", ref)
                    self.assertIn("| `mb " + command + "` |", guide)
                    self.assertIn(command, core)
