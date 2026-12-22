import unittest
from tools.build_universal import ROOT, SKILL, build


class MilestonePackage(unittest.TestCase):
    def test_optional_selection(self):
        path = ROOT / "templates/nb-tracker/01-milestones.md"
        main, selection = path.read_text(encoding="utf-8").split("## Selection / Proje seçimleri")
        self.assertIn("| Baseline | Forecast | Actual |", main)
        self.assertIn("## History / Geçmiş", main)
        rows = [line.strip("|").split("|") for line in selection.splitlines()
                if line.startswith("|")]
        self.assertEqual([len(row) for row in rows], [5, 5, 5])
        self.assertFalse(any(cell.strip() for cell in rows[-1]))
        self.assertIn(selection.strip(), build())

    def test_commands(self):
        core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        ref = (SKILL / "references/milestones.md").read_text(encoding="utf-8")
        self.assertIn("references/milestones.md", core)
        self.assertIn(ref.strip(), build())
        for name in ("KULLANIM-KILAVUZU.md", "USER-GUIDE.md"):
            guide = (ROOT / "docs" / name).read_text(encoding="utf-8")
            for action in ("", " preview", " impact", " apply", " history"):
                command = "`mb milestones" + action + "`"
                self.assertIn(command, core)
                for doc in (guide, ref):
                    self.assertIn("| " + command + " |", doc)

    def test_engine_example(self):
        ref = (SKILL / "references/milestones.md").read_text(encoding="utf-8")
        example = ref.split("## Example only")[1]
        rows = [line.split("|") for line in example.splitlines()
                if line.startswith("| ")][1:]
        self.assertEqual([(r[2].strip(), r[3].strip()) for r in rows],
                         [("04", "Milestone"), ("04", "Milestone"),
                          ("06", "Activity"), ("10", "Milestone")])
        for level in ("Protected", "Pending", "Clear"):
            self.assertIn("| " + level + " |", ref)
