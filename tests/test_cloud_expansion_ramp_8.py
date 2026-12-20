import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_8(self):
        r = simulate({'demand': 100, 'ticks': 8, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [12, 25, 37, 50, 62, 75, 87, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

