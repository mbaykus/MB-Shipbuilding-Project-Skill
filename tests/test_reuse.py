import json
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from tools import create_sister_ship as ship


class Reuse(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ship.ROOT/'templates/project-reuse/Example.json').read_text())

    def test_standard(self):
        self.assertEqual(ship.standard(self.data)['revision'], '1.0')
        for key in ['prices','actuals','permissions','personal']:
            with self.assertRaises(ValueError):
                ship.standard({**self.data,'definitions':{key:['A']}})
