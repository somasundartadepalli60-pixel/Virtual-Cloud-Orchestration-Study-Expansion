import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_6_spread(self):
        r = place([True] * 6, 34, 4, 'spread')
        self.assertEqual(sum(r), 24)
        self.assertEqual(r, [4] * 6)

