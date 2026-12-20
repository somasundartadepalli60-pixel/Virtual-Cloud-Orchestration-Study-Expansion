import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_3(self):
        r = simulate({'demand': 100, 'ticks': 3, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [33, 66, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

