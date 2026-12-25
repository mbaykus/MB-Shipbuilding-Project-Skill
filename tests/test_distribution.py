from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from tools import build_universal as dist


class Distribution(TestCase):
    def test_common_rules(self):
        master = (dist.ROOT / 'AGENTS.md').read_bytes()
        self.assertIn(b'references/choices.md', master)
        for name in ('CLAUDE.md', 'GEMINI.md', '.github/copilot-instructions.md'):
            self.assertEqual(master, (dist.ROOT / name).read_bytes())

    def test_document_copies(self):
        for source, target in [('USER-GUIDE', 'KULLANIM-KILAVUZU'), ('FAQ', 'SSS')]:
            docs = dist.ROOT / 'docs'
            self.assertEqual((docs / (source+'.md')).read_bytes(), (docs / (target+'.md')).read_bytes())

    def test_replaced_file(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder/'unexpected.md').touch()
            with self.assertRaisesRegex(ValueError, 'expected.md.*unexpected.md'):
                dist.public_files(folder, ['expected.md'])

    def test_linked_file(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder/'ref.md').symlink_to(folder/'missing')
            with self.assertRaises(ValueError):
                dist.public_files(folder, ['ref.md'])

    def test_short_chat_sections(self):
        import re
        guide = (dist.ROOT / 'docs/UNIVERSAL.md').read_text(encoding='utf-8')
        instructions = guide.split('<a id="one-topic"></a>')[1].split('## Maintenance')[0]
        self.assertIn('MB-Quick.txt', instructions)
        markers = re.findall(r'`(=== references/[^ ]+ ===)`', instructions)
        self.assertEqual(len(set(markers)), 3)
        full = dist.build()
        for marker in markers:
            self.assertEqual(full.count(marker), 1)
            section = full.split(marker)[1].split('\n=== ', 1)[0].strip()
            self.assertEqual(section, (dist.SKILL / marker.split()[1]).read_text(encoding='utf-8').strip())
        self.assertIn('Never write', dist.quick())

    def test_optional_dependencies(self):
        import sys
        if sys.version_info < (3, 11):
            self.skipTest('TOML metadata check requires Python 3.11+')
        import tomllib
        metadata = tomllib.loads((dist.ROOT / 'pyproject.toml').read_text(encoding='utf-8'))
        project = metadata['project']
        self.assertEqual(project['dependencies'], [])
        self.assertEqual(project['requires-python'], '>=3.9')
        self.assertEqual(metadata['tool']['setuptools']['dynamic']['version']['file'], 'VERSION')
        extras = project['optional-dependencies']
        self.assertEqual(extras, {'excel': ['XlsxWriter==3.2.5'], 'browser': ['playwright==1.51.0']})
        checks = (dist.ROOT / '.github/workflows/checks.yml').read_text(encoding='utf-8')
        for packages in extras.values():
            self.assertIn('pip install ' + packages[0], checks)
