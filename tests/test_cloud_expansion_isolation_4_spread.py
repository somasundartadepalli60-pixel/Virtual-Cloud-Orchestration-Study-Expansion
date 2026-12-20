import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_isolation_4_spread(self):
        r = place([True, False, True, False], 12, 3, 'spread')
        self.assertEqual(r, [3, 0, 3, 0])

