import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_isolation_2_pack(self):
        r = place([True, False], 6, 3, 'pack')
        self.assertEqual(r, [3, 0])

