"""NB-DEMO outputs captured before the reporting refactor."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

import test_owner
from tools import block_progress, demo

EXPECTED = Path(__file__).parent / 'expected'


def examples():
    case = test_owner.Owner()
    try:
        case.setUp()
        yield 'blocks.txt', block_progress.render(case.out)
        for language in ('en', 'tr'):
            yield f'owner-{language}.json', json.dumps(case.report('--lang', language).splitlines(), ensure_ascii=False, indent=2)
        with TemporaryDirectory() as folder:
            reviews = demo.create(Path(folder) / 'NB-DEMO')
            yield 'handover.json', json.dumps(reviews, ensure_ascii=False, indent=2, sort_keys=True)
    finally:
        case.doCleanups()


class ReferenceReports(TestCase):
    def test_examples(self):
        for name, output in examples():
            with self.subTest(name=name):
                self.assertEqual(output.rstrip()+'\n', (EXPECTED/name).read_text(encoding='utf8'))
