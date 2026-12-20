import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_pack_4_8(self):
        r = place([True] * 4, 9, 8, 'pack')
        self.assertEqual(r, [8, 1, 0, 0])
        self.assertEqual(sum(r), 9)

