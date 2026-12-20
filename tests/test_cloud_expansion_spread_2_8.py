import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_spread_2_8(self):
        r = place([True] * 2, 3, 8, 'spread')
        self.assertEqual(sum(r), 3)
        self.assertEqual(max(r) - min(r), 1)
        self.assertTrue(all(0 <= n <= 8 for n in r))

