import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/mb-shipbuilding-project-skill"


class References(unittest.TestCase):
    def test_activities(self):
        rows = (SKILL / "references/activities.md").read_text(encoding="utf-8")
        pairs = re.findall(r"^\| (A\d\d-\d\d) \| [^|]+ \| (\d\d) \| .+", rows, re.M)
        self.assertEqual(len(pairs), 81)
        self.assertEqual(len(set(key for key, _ in pairs)), len(pairs))
        self.assertEqual({reg for _, reg in pairs}, {f"{i:02}" for i in range(14)})

    def test_examples(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for name in ["KULLANIM-KILAVUZU.md", "USER-GUIDE.md"]:
            guide = (ROOT / "docs" / name).read_text(encoding="utf-8")
            for topic in ("init profile resume checkpoint log review weekly delivery "
                          "pre-delivery final-docking docking-checklist underwater-inspection "
                          "final-painting undocking-review cosmetic-review").split():
                self.assertIn(topic, skill)
                self.assertIn("| `mb " + topic, guide)
