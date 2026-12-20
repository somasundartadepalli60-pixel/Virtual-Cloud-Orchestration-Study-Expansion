import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_10(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 10, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [10, 10, 10, 10, 10, 10, 20, 20, 20, 10, 10, 10, 10, 10, 10, 10, 20, 20, 20, 10])
        self.assertEqual(r['demand'], 260)

