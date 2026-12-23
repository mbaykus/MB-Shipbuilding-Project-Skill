"""Check the shared chat instructions and copyable examples."""
import re
import unittest
from tools.build_universal import ROOT, SKILL, build


class CommandNamespace(unittest.TestCase):
    def test_command_examples(self):
        guide = (ROOT / "docs/USER-GUIDE.md").read_text(encoding="utf-8")
        examples = re.findall(r"^\| `([^`]+)`", guide, re.M)
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        for block in re.findall(r"```text\n(.*?)```", home, re.S):
            examples.extend(block.strip().splitlines())
        self.assertTrue(examples)
        core = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for example in examples:
            with self.subTest(example=example):
                self.assertRegex(example, r"^mb (?!mb )\S")
                self.assertIn("mb " + example.split()[1], core)

    def test_help_and_conflict_rules(self):
        for source in ((SKILL / "SKILL.md").read_text(encoding="utf-8"), build()):
            for rule in ("`mb help`", "`mb help delivery`", "Bare short forms",
                         "other skills", "never trigger a command", "Never guess a write",
                         "without a prefix", "without a hull or user profile"):
                self.assertIn(rule, source)

    def test_home_command_guide(self):
        import xml.etree.ElementTree as ET
        ET.parse(ROOT/'docs/assets/shipyard.svg')
        home=(ROOT/'README.md').read_text()
        section=home.split('<a id="commands"></a>')[1].split('## Shipyard handbook')[0]
        rows=re.findall(r'^\| `mb ([a-z-]+(?: [a-z-]+)*)` \| [^|\n]+<br>[^|\n]+ \|$',section,re.M)
        self.assertEqual(len(rows),len(set(rows)))
        self.assertIn(f'{len(rows)} commands and subcommands',section)
        core=(SKILL/'SKILL.md').read_text().split('---\n',2)[2]
        names=set(re.findall(r'`mb ([a-z-]+(?: [a-z-]+)*)`',core))
        names.discard('help delivery')  # example argument
        self.assertFalse(names-set(rows))
        self.assertEqual(set(re.findall(r'\bmb ([a-z][a-z-]*)',core)),{cmd.split()[0] for cmd in rows})
        self.assertEqual(home.count('<details>'),home.count('</details>'))
