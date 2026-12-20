import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_5(self):
        r = simulate({'demand': 100, 'ticks': 5, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [20, 40, 60, 80, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

