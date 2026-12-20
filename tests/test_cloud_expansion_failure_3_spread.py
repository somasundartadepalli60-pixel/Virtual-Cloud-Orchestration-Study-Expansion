import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_failure_3_spread(self):
        r = simulate({'hosts': 3, 'slots': 4, 'replicas': 3, 'ticks': 5, 'demand': 50, 'failure': 1, 'recovery': 0, 'autoscale': False, 'workload': 'steady', 'policy': 'spread'})
        self.assertEqual(r['served'], 0)
        self.assertEqual(r['dropped'], 250)
        self.assertEqual(r['availability'], 0.0)
        self.assertTrue(all(t['running'] == 0 for t in r['timeline']))
        self.assertTrue(all(t['pending'] == 3 for t in r['timeline']))

