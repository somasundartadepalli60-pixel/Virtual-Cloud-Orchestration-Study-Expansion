import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_10(self):
        r = simulate({'demand': 100, 'ticks': 10, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

