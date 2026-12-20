import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_burst_35(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 4, 'demand': 35, 'ticks': 20, 'failure': 0, 'workload': 'burst', 'autoscale': False})
        self.assertEqual([t['demand'] for t in r['timeline']], [35, 35, 35, 35, 35, 35, 70, 70, 70, 35, 35, 35, 35, 35, 35, 35, 70, 70, 70, 35])
        self.assertEqual(r['demand'], 910)

