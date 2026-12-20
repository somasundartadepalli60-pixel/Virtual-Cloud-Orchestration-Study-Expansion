import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_spread_6_2(self):
        r = place([True] * 6, 7, 2, 'spread')
        self.assertEqual(sum(r), 7)
        self.assertEqual(max(r) - min(r), 1)
        self.assertTrue(all(0 <= n <= 2 for n in r))

