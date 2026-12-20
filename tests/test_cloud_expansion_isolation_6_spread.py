import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_isolation_6_spread(self):
        r = place([True, False, True, False, True, False], 18, 3, 'spread')
        self.assertEqual(r, [3, 0, 3, 0, 3, 0])

