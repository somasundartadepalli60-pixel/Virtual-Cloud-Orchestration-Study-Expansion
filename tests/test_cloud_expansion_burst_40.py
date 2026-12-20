import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_40(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 40, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [40, 40, 40, 40, 40, 40, 80, 80, 80, 40, 40, 40, 40, 40, 40, 40, 80, 80, 80, 40])
        self.assertEqual(r['demand'], 1040)

