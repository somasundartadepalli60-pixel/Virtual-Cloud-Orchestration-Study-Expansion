import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_pack_2_4(self):
        r = place([True] * 2, 5, 4, 'pack')
        self.assertEqual(r, [4, 1])
        self.assertEqual(sum(r), 5)

