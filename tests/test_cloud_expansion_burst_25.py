import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_25(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 25, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [25, 25, 25, 25, 25, 25, 50, 50, 50, 25, 25, 25, 25, 25, 25, 25, 50, 50, 50, 25])
        self.assertEqual(r['demand'], 650)

