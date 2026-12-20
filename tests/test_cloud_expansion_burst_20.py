import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_20(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 20, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [20, 20, 20, 20, 20, 20, 40, 40, 40, 20, 20, 20, 20, 20, 20, 20, 40, 40, 40, 20])
        self.assertEqual(r['demand'], 520)

