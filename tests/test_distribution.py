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
