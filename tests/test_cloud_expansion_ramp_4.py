import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_4(self):
        r = simulate({'demand': 100, 'ticks': 4, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [25, 50, 75, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

