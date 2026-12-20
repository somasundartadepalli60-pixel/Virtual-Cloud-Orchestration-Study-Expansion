import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_4_spread(self):
        r = place([True] * 4, 26, 4, 'spread')
        self.assertEqual(sum(r), 16)
        self.assertEqual(r, [4] * 4)

