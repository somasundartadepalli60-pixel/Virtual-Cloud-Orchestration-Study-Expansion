import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_cost_2_20(self):
        r = simulate({'hosts': 2, 'slots': 4, 'replicas': 2, 'ticks': 20, 'failure': 0, 'autoscale': False, 'host_cost': 0.5, 'replica_cost': 0.25})
        self.assertAlmostEqual(r['cost'], 30.0)
        self.assertEqual(r['cost'], r['timeline'][-1]['cost'])

