import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_validation_demand_high(self):
        with self.assertRaises(ValueError):
            validate({'demand': 5001})

