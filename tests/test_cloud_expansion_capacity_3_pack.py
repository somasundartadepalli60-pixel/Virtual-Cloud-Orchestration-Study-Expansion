import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_capacity_3_pack(self):
        r = place([True] * 3, 22, 4, 'pack')
        self.assertEqual(sum(r), 12)
        self.assertEqual(r, [4] * 3)

