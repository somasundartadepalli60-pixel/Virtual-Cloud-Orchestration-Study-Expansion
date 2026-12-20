import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_validation_ticks_zero(self):
        with self.assertRaises(ValueError):
            validate({'ticks': 0})

