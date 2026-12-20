import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_isolation_3_spread(self):
        r = place([True, False, True], 9, 3, 'spread')
        self.assertEqual(r, [3, 0, 3])

