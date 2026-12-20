import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_55(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 55, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [55, 55, 55, 55, 55, 55, 110, 110, 110, 55, 55, 55, 55, 55, 55, 55, 110, 110, 110, 55])
        self.assertEqual(r['demand'], 1430)

