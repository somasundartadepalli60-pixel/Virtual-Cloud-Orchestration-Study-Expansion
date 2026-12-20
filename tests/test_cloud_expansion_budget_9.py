import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_budget_9(self):
        r = simulate({'hosts': 4, 'slots': 4, 'replicas': 4, 'ticks': 10, 'failure': 0, 'autoscale': False, 'host_cost': 0.5, 'replica_cost': 0.125, 'budget': 9})
        self.assertEqual(r['cost'], 25.0)
        self.assertEqual(r['budget_exceeded'], True)

