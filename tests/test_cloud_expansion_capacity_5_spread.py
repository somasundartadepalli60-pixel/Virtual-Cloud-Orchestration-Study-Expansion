import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_5_spread(self):
        r = place([True] * 5, 30, 4, 'spread')
        self.assertEqual(sum(r), 20)
        self.assertEqual(r, [4] * 5)

