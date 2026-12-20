import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_cost_3_10(self):
        r = simulate({'hosts': 3, 'slots': 4, 'replicas': 3, 'ticks': 10, 'failure': 0, 'autoscale': False, 'host_cost': 0.5, 'replica_cost': 0.25})
        self.assertAlmostEqual(r['cost'], 22.5)
        self.assertEqual(r['cost'], r['timeline'][-1]['cost'])

