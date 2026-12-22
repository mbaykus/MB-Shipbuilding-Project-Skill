import unittest
from tools.build_universal import ROOT, SKILL, build


class Settings(unittest.TestCase):
    def test_blank_shared_template(self):
        path = "templates/settings/PROJECT-SETTINGS.md"
        template = (ROOT / path).read_text(encoding="utf-8")
        self.assertIn("Hull / Tekne** — TBD", template)
        self.assertIn("=== " + path + " ===\n" + template.strip(), build())
        rows = [line.strip("|").split("|") for line in template.splitlines()
                if line.startswith("|")]
        self.assertEqual([len(row) for row in rows], [4, 4, 4, 8, 8, 8])
        for row in (rows[2], rows[5]):
            self.assertFalse(any(cell.strip() for cell in row))

    def test_command_coverage(self):
        core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        ref = (SKILL / "references/settings.md").read_text(encoding="utf-8")
        self.assertIn("references/settings.md", core)
        self.assertIn(ref.strip(), build())
        for name in ("KULLANIM-KILAVUZU.md", "USER-GUIDE.md"):
            guide = (ROOT / "docs" / name).read_text(encoding="utf-8")
            for action in ("", " project", " personal", " explain", " history",
                           " update", " reset", " undo"):
                command = "`mb settings" + action + "`"
                with self.subTest(guide=name, command=command):
                    self.assertIn(command, core)
                    self.assertIn("| " + command + " |", ref)
                    self.assertIn("| " + command + " |", guide)
