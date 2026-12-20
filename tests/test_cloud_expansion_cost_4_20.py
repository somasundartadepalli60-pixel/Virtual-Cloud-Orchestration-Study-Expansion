import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_cost_4_20(self):
        r = simulate({'hosts': 4, 'slots': 4, 'replicas': 4, 'ticks': 20, 'failure': 0, 'autoscale': False, 'host_cost': 0.5, 'replica_cost': 0.25})
        self.assertAlmostEqual(r['cost'], 60.0)
        self.assertEqual(r['cost'], r['timeline'][-1]['cost'])

