import unittest
from engine import validate, place, simulate, compare


class CloudRegression(unittest.TestCase):
    def test_comparison_110(self):
        r = compare({'demand': 110, 'ticks': 10, 'failure': 0, 'workload': 'steady'})
        self.assertEqual(len(r), 4)
        self.assertEqual([x['name'] for x in r], ['Configured', 'Fixed spread', 'Elastic spread', 'Elastic pack'])
        self.assertFalse(r[1]['result']['config']['autoscale'])
        self.assertTrue(r[2]['result']['config']['autoscale'])
        self.assertEqual(r[3]['result']['config']['policy'], 'pack')

