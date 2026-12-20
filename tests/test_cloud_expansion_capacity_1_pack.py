import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_1_pack(self):
        r = place([True] * 1, 14, 4, 'pack')
        self.assertEqual(sum(r), 4)
        self.assertEqual(r, [4] * 1)

