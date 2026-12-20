import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_steady_40_spread(self):
        r = simulate({'hosts': 4, 'slots': 4, 'replicas': 4, 'throughput': 10, 'demand': 40, 'ticks': 10, 'failure': 0, 'autoscale': False, 'workload': 'steady', 'policy': 'spread'})
        self.assertEqual(r['demand'], 400)
        self.assertEqual(r['served'], 400)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(len(r['timeline']), 10)
        self.assertTrue(all(t['running'] == 4 for t in r['timeline']))

