import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_spread_5_4(self):
        r = place([True] * 5, 6, 4, 'spread')
        self.assertEqual(sum(r), 6)
        self.assertEqual(max(r) - min(r), 1)
        self.assertTrue(all(0 <= n <= 4 for n in r))

