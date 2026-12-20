import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_isolation_3_pack(self):
        r = place([True, False, True], 9, 3, 'pack')
        self.assertEqual(r, [3, 0, 3])

