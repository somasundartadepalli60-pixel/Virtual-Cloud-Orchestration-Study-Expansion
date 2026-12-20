import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_spread_2_4(self):
        r = place([True] * 2, 3, 4, 'spread')
        self.assertEqual(sum(r), 3)
        self.assertEqual(max(r) - min(r), 1)
        self.assertTrue(all(0 <= n <= 4 for n in r))

