import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_13(self):
        r = simulate({'demand': 100, 'ticks': 13, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [7, 15, 23, 30, 38, 46, 53, 61, 69, 76, 84, 92, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

