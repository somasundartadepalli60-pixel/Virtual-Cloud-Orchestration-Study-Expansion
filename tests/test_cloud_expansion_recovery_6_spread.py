import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_recovery_6_spread(self):
        r = simulate({'hosts': 6, 'slots': 4, 'replicas': 6, 'throughput': 10, 'demand': 100, 'ticks': 6, 'failure': 1, 'recovery': 1, 'autoscale': False, 'workload': 'steady', 'policy': 'spread'})
        self.assertEqual([t['running'] for t in r['timeline']], [0, 6, 0, 6, 0, 6])
        self.assertTrue(any('recovered' in e for t in r['timeline'] for e in t['events']))
        self.assertEqual(r['served'], 180)

