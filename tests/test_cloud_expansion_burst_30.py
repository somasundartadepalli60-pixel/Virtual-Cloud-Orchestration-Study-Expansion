import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_30(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 30, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [30, 30, 30, 30, 30, 30, 60, 60, 60, 30, 30, 30, 30, 30, 30, 30, 60, 60, 60, 30])
        self.assertEqual(r['demand'], 780)

