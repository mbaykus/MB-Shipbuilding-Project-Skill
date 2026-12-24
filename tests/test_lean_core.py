import csv
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from tools import pilot
from tools.build_universal import SKILL, build


class LeanCore(unittest.TestCase):
    def test_routes_and_limits(self):
        core = (SKILL/'SKILL.md').read_text(encoding='utf8')
        self.assertLessEqual(len(core.encode()), 25000)
        portable = build()
        for name, key in [('session', 'SESSION_LOG'), ('workflows', 'mb checkpoint'),
                          ('progress', 'Block report comparison'), ('intake', 'Source mapping'),
                          ('risks', 'Order deadlines'), ('weekly-planning', 'Weekly owner draft')]:
            route = f'references/{name}.md'
            self.assertIn(f'({route})', core)
            body = (SKILL/route).read_text(encoding='utf8').strip()
            self.assertIn(key, body)
            self.assertEqual(portable.count(body), 1)
        for heading in ('## Block report comparison', '## Weekly owner draft', '## Source mapping'):
            self.assertEqual(portable.count(heading), 1)

    def test_extended_pilot(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)/'pilot.zip'
            pilot.build(target)
            with ZipFile(target) as archive:
                rows = list(csv.DictReader(archive.read('experience.csv').decode().splitlines()))
                self.assertEqual(len(rows), 48)
                self.assertEqual(len({(r['Host'],r['Case'],r['Language']) for r in rows}), 48)
                for row in rows:
                    self.assertEqual(row['Outcome'], 'UNTESTED')
                    self.assertTrue(row['Expected'])
                    self.assertIn('NB-DEMO', archive.read(f"{row['Language']}/{row['Case']}.txt").decode())
