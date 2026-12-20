import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_6(self):
        r = simulate({'demand': 100, 'ticks': 6, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [16, 33, 50, 66, 83, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

