import unittest
from tools.build_universal import ROOT, OUTPUT, build


class Universal(unittest.TestCase):
    def test_portable(self):
        text = build()
        self.assertEqual(OUTPUT.read_text(encoding="utf-8"), text)
        for name, count in [('templates/nb-tracker', 14), ('templates/memory', 5),
                            ('references', 2), ('vessel-profiles', 19)]:
            self.assertEqual(text.count('=== ' + name + '/'), count)
        self.assertIn('v' + (ROOT / 'VERSION').read_text().strip(), text)
        self.assertNotIn('/mb-shipbuilding-project-skill ', text)

    def test_entry_points(self):
        for path in ['AGENTS.md', 'GEMINI.md', 'CLAUDE.md', '.github/copilot-instructions.md']:
            target = 'skills/mb-shipbuilding-project-skill/SKILL.md'
            self.assertIn(target, (ROOT / path).read_text(encoding='utf-8'))
            self.assertTrue((ROOT / target).is_file())
