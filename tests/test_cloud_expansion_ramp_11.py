import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_11(self):
        r = simulate({'demand': 100, 'ticks': 11, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [9, 18, 27, 36, 45, 54, 63, 72, 81, 90, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

