import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_autoscale_20_spread(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 2, 'throughput': 10, 'demand': 20, 'ticks': 5, 'failure': 0, 'workload': 'steady', 'autoscale': True, 'policy': 'spread'})
        self.assertTrue(all(t['desired'] == 3 for t in r['timeline']))
        self.assertTrue(all(t['running'] == 3 for t in r['timeline']))
        self.assertEqual(r['dropped'], 0)

