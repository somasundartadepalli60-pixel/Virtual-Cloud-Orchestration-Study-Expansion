import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_5(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 5, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [5, 5, 5, 5, 5, 5, 10, 10, 10, 5, 5, 5, 5, 5, 5, 5, 10, 10, 10, 5])
        self.assertEqual(r['demand'], 130)

