"""Keep navigation labels aligned with both copies of the user guide."""
import re
import unittest
from tools.build_universal import ROOT


class GuideLinks(unittest.TestCase):
    def setUp(self):
        self.home = (ROOT/'README.md').read_text(encoding='utf-8')
        self.plan = (ROOT/'REV-PLAN.md').read_text(encoding='utf-8')
        self.guide = (ROOT/'docs/USER-GUIDE.md').read_text(encoding='utf-8')

    def test_home_destinations(self):
        for label, anchor in [('Company templates', 'company-templates'),
                              ('Sister ship setup', 'sister-ships'),
                              ('System handover', 'system-handover')]:
            with self.subTest(label=label):
                link = rf'\[{label} / [^\]]+\]\(docs/USER-GUIDE.md#{anchor}\)'
                self.assertTrue(re.search(link, self.home))
                self.assertIn(f'](#{anchor})', self.guide)

    def test_guide_targets(self):
        links = re.findall(r'\[([^\]]+)\]\(docs/USER-GUIDE.md#([^)]+)\)', self.plan)
        self.assertTrue(links)
        for name in ('USER-GUIDE.md', 'KULLANIM-KILAVUZU.md'):
            guide = (ROOT/'docs'/name).read_text(encoding='utf-8')
            anchors = re.findall(r'<a id="([^"]+)"></a>\s*#+ (.+)', guide)
            self.assertEqual(len(anchors), len(dict(anchors)))
            headings = dict(anchors)
            # Older revision titles describe several tasks under one shorter heading.
            aliases = {'modules':'Modules', 'workflows-and-approvals':'Workflows and approvals',
                       'import-and-resume':'Import and resume', 'commands':'Commands',
                       'document-review':'Project document review'}
            for title in re.findall(r'^## (.+)$', guide, re.M):
                headings.setdefault(title.lower().replace(' ', '-'), title)
            for label, anchor in links:
                with self.subTest(guide=name, anchor=anchor):
                    self.assertIn(aliases.get(anchor, label), headings.get(anchor, ''))
            self.assertNotIn('<a id="handover">', guide)

    def test_all_guide_fragments(self):
        for name in ('USER-GUIDE.md', 'KULLANIM-KILAVUZU.md'):
            guide = (ROOT/'docs'/name).read_text(encoding='utf-8')
            ids = re.findall(r'<a id="([^"]+)"></a>', guide)
            ids.extend(title.lower().replace(' ', '-') for title in
                       re.findall(r'^## ([\w ]+)$', guide, re.M))
            fragments = re.findall(r'\]\(docs/' + re.escape(name) + r'#([^)]+)\)', self.home + self.plan)
            fragments.extend(re.findall(r'\]\(#([^)]+)\)', guide))
            for source in ('FAQ.md', 'SSS.md'):
                faq = (ROOT/'docs'/source).read_text(encoding='utf-8')
                fragments.extend(re.findall(r'\]\(' + re.escape(name) + r'#([^)]+)\)', faq))
            for anchor in set(fragments):
                with self.subTest(guide=name, anchor=anchor):
                    self.assertEqual(ids.count(anchor), 1)
