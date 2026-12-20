import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_random_seed_10(self):
        config = {'seed': 10, 'workload': 'random', 'demand': 100, 'ticks': 20}
        a = simulate(config)
        b = simulate(config)
        self.assertEqual(a, b)
        self.assertTrue(all(0 <= t['demand'] <= 200 for t in a['timeline']))

