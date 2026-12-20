import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_validation_replicas_zero(self):
        with self.assertRaises(ValueError):
            validate({'replicas': 0})

