import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_invariants_11(self):
        r = simulate({'seed': 11, 'ticks': 30, 'failure': 0.2, 'recovery': 0.5, 'autoscale': True})
        self.assertEqual(r['demand'], r['served'] + r['dropped'])
        for t in r['timeline']:
            self.assertEqual(t['running'], sum(t['allocation']))
            self.assertEqual(t['pending'], t['desired'] - t['running'])
            self.assertEqual(t['demand'], t['served'] + t['dropped'])
            self.assertTrue(all(0 <= n <= r['config']['slots'] for n in t['allocation']))
            self.assertTrue(all(up or n == 0 for up, n in zip(t['healthy'], t['allocation'])))

