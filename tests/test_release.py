import json
import re
import sys
import unittest
from tools.build_universal import ROOT, SKILL, build

sys.path.insert(0, str(SKILL))
from preview import preview, render


class Release(unittest.TestCase):
    def test_version_and_roadmap(self):
        version = (ROOT / "VERSION").read_text().strip()
        plan = (ROOT / "REV-PLAN.md").read_text(encoding="utf-8")
        history = re.findall(r"^\| (REV-\d+(?:[A-Z]|\.\d+)?) \| (v[\d.]+) \|", plan, re.M)
        self.assertEqual(len(history), len(set(k for k, v in history)))
        self.assertEqual(len(history), len(set(v for k, v in history)))
        current = (ROOT / "CHANGELOG.md").read_text(encoding="utf8")
        headings = re.findall(r"^## (v[0-9.]+) ", current, re.M)
        self.assertEqual(len(headings), len(set(headings)))
        rev, tag = history[-1]
        self.assertEqual(tag, "v" + version)
        self.assertIn(f"**Güncel sürüm** — {rev} · {tag}", plan)
        self.assertIn("**Sıradaki öneri**", plan)
        self.assertIn("**Karar**", plan)
        self.assertIn(f"## {tag} · {rev}", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
        self.assertIn(plan.strip(), build())
        self.assertIn("=== references/terminology.md ===", build())

    def test_profile_translations(self):
        rows = preview([f"{i:02}" for i in range(1, 19)])
        terms = json.loads((SKILL / "preview-tr.json").read_text(encoding="utf-8"))
        self.assertEqual(set(terms), {check for _, _, check in rows})
        tr, en = list(render(rows)), list(render(rows, "en"))
        for i, (_, _, check) in enumerate(rows, 2):
            self.assertIn(terms[check], tr[i])
            self.assertIn(check, en[i])
        self.assertIn("Kayıt", tr[0])
        self.assertIn("Register", en[0])
