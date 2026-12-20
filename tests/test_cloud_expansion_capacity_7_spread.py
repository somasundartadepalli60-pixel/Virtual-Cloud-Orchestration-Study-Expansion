import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_7_spread(self):
        r = place([True] * 7, 38, 4, 'spread')
        self.assertEqual(sum(r), 28)
        self.assertEqual(r, [4] * 7)

