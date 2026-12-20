import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_recovery_2_spread(self):
        r = simulate({'hosts': 2, 'slots': 4, 'replicas': 2, 'throughput': 10, 'demand': 100, 'ticks': 6, 'failure': 1, 'recovery': 1, 'autoscale': False, 'workload': 'steady', 'policy': 'spread'})
        self.assertEqual([t['running'] for t in r['timeline']], [0, 2, 0, 2, 0, 2])
        self.assertTrue(any('recovered' in e for t in r['timeline'] for e in t['events']))
        self.assertEqual(r['served'], 60)

