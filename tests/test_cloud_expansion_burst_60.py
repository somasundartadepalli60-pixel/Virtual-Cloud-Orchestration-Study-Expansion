import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_60(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 60, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [60, 60, 60, 60, 60, 60, 120, 120, 120, 60, 60, 60, 60, 60, 60, 60, 120, 120, 120, 60])
        self.assertEqual(r['demand'], 1560)

