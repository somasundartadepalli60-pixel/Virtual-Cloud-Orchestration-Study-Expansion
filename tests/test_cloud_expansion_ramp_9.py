import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_ramp_9(self):
        r = simulate({'demand': 100, 'ticks': 9, 'failure': 0, 'workload': 'ramp'})
        self.assertEqual([t['demand'] for t in r['timeline']], [11, 22, 33, 44, 55, 66, 77, 88, 100])
        self.assertEqual(r['timeline'][-1]['demand'], 100)

