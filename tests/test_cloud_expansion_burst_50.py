import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_50(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 50, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [50, 50, 50, 50, 50, 50, 100, 100, 100, 50, 50, 50, 50, 50, 50, 50, 100, 100, 100, 50])
        self.assertEqual(r['demand'], 1300)

