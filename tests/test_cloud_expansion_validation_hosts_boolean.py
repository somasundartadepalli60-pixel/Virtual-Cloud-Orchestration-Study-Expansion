import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_validation_hosts_boolean(self):
        with self.assertRaises(ValueError):
            validate({'hosts': True})

