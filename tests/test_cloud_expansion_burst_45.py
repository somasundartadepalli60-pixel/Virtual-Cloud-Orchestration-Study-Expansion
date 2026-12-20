import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_45(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 45, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [45, 45, 45, 45, 45, 45, 90, 90, 90, 45, 45, 45, 45, 45, 45, 45, 90, 90, 90, 45])
        self.assertEqual(r['demand'], 1170)

