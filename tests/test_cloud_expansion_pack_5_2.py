import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_pack_5_2(self):
        r = place([True] * 5, 3, 2, 'pack')
        self.assertEqual(r, [2, 1, 0, 0, 0])
        self.assertEqual(sum(r), 3)

