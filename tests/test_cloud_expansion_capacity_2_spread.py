import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_2_spread(self):
        r = place([True] * 2, 18, 4, 'spread')
        self.assertEqual(sum(r), 8)
        self.assertEqual(r, [4] * 2)

