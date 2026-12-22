import json
import unittest
from tools.build_universal import ROOT, SKILL, build


class Decisions(unittest.TestCase):
    def test_portable(self):
        core = (SKILL / 'SKILL.md').read_text(encoding='utf8')
        self.assertIn('references/choices.md', core)
        self.assertIn('Skip the form', core)
        portable = build()
        for phrase in ('mb.questions.v1', 'mb.choices.v1','2A+C', 'Other / Your note', 'Diğer / Kullanıcı notu'):
            self.assertIn(phrase, portable)

    def test_custom_questions(self):
        folder = ROOT / 'templates/selection'
        form = (folder / 'MB-Choices.html').read_text(encoding='utf8')
        self.assertNotIn('<script src',form)
        sample = json.loads((folder / 'Example-Questions.json').read_text(encoding='utf8'))
        self.assertIn(sample['schema'],form)
        parent,child = sample['form'][1:3]
        self.assertEqual(parent[2], 'many')
        self.assertEqual(child[5], [parent[0],1])
        self.assertIn("?'checkbox':'radio'",form)
