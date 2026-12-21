import unittest
from tools.build_universal import ROOT, OUTPUT, build


class Universal(unittest.TestCase):
    def test_portable(self):
        text = build()
        self.assertEqual(OUTPUT.read_text(encoding="utf-8"), text)
        for name, count in [('templates/nb-tracker', 14), ('templates/memory', 5),
                            ('references', 3), ('vessel-profiles', 19)]:
            self.assertEqual(text.count('=== ' + name + '/'), count)
        self.assertIn('v' + (ROOT / 'VERSION').read_text().strip(), text)
        self.assertNotIn('/mb-shipbuilding-project-skill ', text)

    def test_entry_points(self):
        for path in ['AGENTS.md', 'GEMINI.md', 'CLAUDE.md', '.github/copilot-instructions.md']:
            target = 'skills/mb-shipbuilding-project-skill/SKILL.md'
            self.assertIn(target, (ROOT / path).read_text(encoding='utf-8'))
            self.assertTrue((ROOT / target).is_file())

    def test_roles(self):
        import re
        roles = (ROOT / "skills/mb-shipbuilding-project-skill/references/roles.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (.+?) \| ([0-9, ]+) \|", roles, re.M)
        self.assertEqual(len(rows), 24)
        for name, registers in rows:
            self.assertIn(name, build())
            self.assertTrue(all(0 <= int(reg) <= 13 for reg in registers.split(",")))
        for guide in ("KULLANIM-KILAVUZU.md", "USER-GUIDE.md"):
            self.assertIn("role reset", (ROOT / "docs" / guide).read_text(encoding="utf-8"))

    def test_profile_separation(self):
        text = build()
        roles = text.split("=== references/roles.md ===", 1)[1].split("\n=== ", 1)[0]
        schema, topics = roles.split("## Focus lookup", 1)
        for field in ("profession", "organization", "project_roles", "disciplines"):
            self.assertIn("| " + field + " |", schema)
        self.assertNotIn("| Gemi inşa mühendisi / Naval architect |", topics)
        self.assertIn("Classification surveyor | 03, 09, 11", topics)
        self.assertIn("Stability and weight control | 02, 03, 10", topics)
        self.assertIn("Borucuyum. | Piping focus | Profession, employer, formal title", schema)
        self.assertIn("Machinery outfitting, degree", schema)
        self.assertIn("P0-03", schema)
