import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_12(self):
        r = simulate({'demand': 100, 'ticks': 12, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [8, 16, 25, 33, 41, 50, 58, 66, 75, 83, 91, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

