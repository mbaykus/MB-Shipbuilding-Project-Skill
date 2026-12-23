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
        plan = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
        history = re.findall(r"^\| (v\d+\.\d+\.\d+) \|", plan, re.M)
        self.assertEqual(len(history), len(set(history)))
        self.assertEqual(history, sorted(history, key=lambda t: tuple(map(int, t[1:].split('.')))))
        current = (ROOT / "CHANGELOG.md").read_text(encoding="utf8")
        headings = re.findall(r"^## (v\d+\.\d+\.\d+) — .+ / .+$", current, re.M)
        self.assertEqual(headings, history[::-1])
        self.assertEqual(len(headings), current.count('\n## '))
        self.assertNotRegex(plan + current, r'\bREV-+\d')
        tag = "v" + version
        self.assertEqual(history[-1], tag)
        self.assertIn(f"**Current release** — {tag}", plan)
        self.assertIn(f"**Güncel sürüm** — {tag}", plan)
        self.assertIn("**Sıradaki öneri**", plan)
        self.assertIn("**Karar**", plan)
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

    def test_single_version_label(self):
        tag = 'v' + (ROOT / 'VERSION').read_text().strip()
        self.assertRegex(tag, r'^v(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}$')
        for path in (ROOT/'README.md', SKILL/'SKILL.md', ROOT/'MB-Universal.txt', ROOT/'MB-Quick.txt',
                     *(ROOT/'docs'/n for n in ('FAQ.md','SSS.md','USER-GUIDE.md','KULLANIM-KILAVUZU.md'))):
            with self.subTest(path=path.name):
                text = path.read_text(encoding='utf-8')
                self.assertIn(tag, text)
                self.assertNotRegex(text, r'\bREV-+\d')
        self.assertIn(f'/badge/version-{tag}-', (ROOT/'README.md').read_text(encoding='utf-8'))

    def test_roadmap_references(self):
        self.assertTrue((ROOT/'ROADMAP.md').is_file())
        for name in ('AGENTS.md','CLAUDE.md','GEMINI.md','.github/copilot-instructions.md',
                     'README.md','docs/USER-GUIDE.md','docs/FAQ.md','MB-Universal.txt'):
            with self.subTest(name=name):
                text = (ROOT/name).read_text(encoding='utf-8')
                self.assertIn('ROADMAP.md', text)
                self.assertNotIn('REV' + '-PLAN.md', text)
