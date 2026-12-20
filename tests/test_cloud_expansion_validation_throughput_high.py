import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_validation_throughput_high(self):
        with self.assertRaises(ValueError):
            validate({'throughput': 1001})

