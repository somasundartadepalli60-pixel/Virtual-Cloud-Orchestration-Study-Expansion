import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_cost_3_5(self):
        r = simulate({'hosts': 3, 'slots': 4, 'replicas': 3, 'ticks': 5, 'failure': 0, 'autoscale': False, 'host_cost': 0.5, 'replica_cost': 0.25})
        self.assertAlmostEqual(r['cost'], 11.25)
        self.assertEqual(r['cost'], r['timeline'][-1]['cost'])

