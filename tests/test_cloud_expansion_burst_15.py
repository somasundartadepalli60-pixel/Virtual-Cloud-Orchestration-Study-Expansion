import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_15(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 15, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [15, 15, 15, 15, 15, 15, 30, 30, 30, 15, 15, 15, 15, 15, 15, 15, 30, 30, 30, 15])
        self.assertEqual(r['demand'], 390)

