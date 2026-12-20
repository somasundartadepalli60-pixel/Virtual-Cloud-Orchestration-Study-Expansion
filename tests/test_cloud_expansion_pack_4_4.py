import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_pack_4_4(self):
        r = place([True] * 4, 5, 4, 'pack')
        self.assertEqual(r, [4, 1, 0, 0])
        self.assertEqual(sum(r), 5)

