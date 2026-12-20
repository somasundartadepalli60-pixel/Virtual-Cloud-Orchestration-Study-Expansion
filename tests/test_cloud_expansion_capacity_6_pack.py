import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_6_pack(self):
        r = place([True] * 6, 34, 4, 'pack')
        self.assertEqual(sum(r), 24)
        self.assertEqual(r, [4] * 6)

