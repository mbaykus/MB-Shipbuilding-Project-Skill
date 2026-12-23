import unittest
from tools.risks import risk_details


class TrendArrows(unittest.TestCase):
    def test_arrows(self):
        for value in ('↑ Artıyor','→ Sabit','↓ Azalıyor','↑ Rising'):
            with self.subTest(value=value):
                self.assertFalse(risk_details({'Trend':value},'High')['warnings'])
        self.assertIn('çeliş',str(risk_details({'Trend':'↓ Artıyor'},'High')['warnings']))
        self.assertTrue(risk_details({'Trend':'other'},'High')['warnings'])
