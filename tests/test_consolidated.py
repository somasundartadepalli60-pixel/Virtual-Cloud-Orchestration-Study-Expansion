"""Data-driven regression suite; original source identifiers are stored in the manifest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio_shared.test_loader import register_cases
from engine import simulate
from engine import simulate, compare, place, validate
from engine import simulate, validate, place, compare
import unittest


def case_0000(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(len(result['timeline']), config['ticks'])
    self.assertEqual(result['served'] + result['dropped'], result['demand'])
    self.assertEqual(result['served'], sum((row['served'] for row in result['timeline'])))
    self.assertEqual(result['demand'], sum((row['demand'] for row in result['timeline'])))
    for row in result['timeline']:
        self.assertEqual(row['running'], sum(row['allocation']))
        self.assertEqual(row['running'] + row['pending'], row['desired'])
        self.assertLessEqual(row['served'], row['running'] * config['throughput'])
        self.assertEqual(row['served'] + row['dropped'], row['demand'])
        for up, count in zip(row['healthy'], row['allocation']):
            self.assertTrue(0 <= count <= (config['slots'] if up else 0))


def case_0001(self, _case_values):
    self.assertEqual(place([True] * 3, 5, 4, 'spread'), [2, 2, 1])
    self.assertEqual(place([True] * 3, 5, 4, 'pack'), [4, 1, 0])


def case_0002(self, _case_values):
    self.assertEqual(place([False, True], 4, 2, 'pack'), [0, 2])


def case_0003(self, _case_values):
    r = simulate({'failure': 1, 'recovery': 0})
    self.assertEqual(r['served'], 0)


def case_0004(self, _case_values):
    self.assertIsNone(simulate({'demand': 0})['availability'])


def case_0005(self, _case_values):
    for data in ({'hosts': 0}, {'replicas': 901}, {'failure': float('nan')}, {'autoscale': 1}, {'unknown': 1}):
        with self.subTest(data=data), self.assertRaises(ValueError):
            validate(data)


def case_0006(self, _case_values):
    self.assertEqual(len(compare({})), 4)


def case_0007(self, _case_values):
    self.assertTrue(simulate({'budget': 0})['budget_exceeded'])


def case_0008(self, _case_values):
    self.assertEqual(simulate({}), simulate({}))


def case_0009(self, _case_values):
    r = simulate(_case_values[0])
    for row in r['timeline']:
        self.assertEqual(row['desired'], _case_values[1])
        self.assertEqual(row['running'], _case_values[2])
        self.assertEqual(row['pending'], 0)
        self.assertEqual(row['served'], _case_values[3])
    self.assertEqual(r['availability'], 100.0)


def case_0010(self, _case_values):
    r = simulate(_case_values[0])
    self.assertEqual(r['cost'], 20.0)
    self.assertTrue(r['budget_exceeded'])
    self.assertIn('Estimated spending exceeds the configured budget.', r['recommendations'])


def case_0011(self, _case_values):
    r = simulate(_case_values[0])
    self.assertAlmostEqual(r['cost'], _case_values[1], places=6)
    self.assertFalse(r['budget_exceeded'])
    for row in r['timeline']:
        self.assertAlmostEqual(row['cost'], row['tick'] * _case_values[2], places=6)


def case_0012(self, _case_values):
    r = simulate(_case_values[0])
    for row in r['timeline']:
        if row['tick'] % 2:
            self.assertEqual(row['running'], 0)
            self.assertEqual(row['served'], 0)
            self.assertEqual(row['healthy'], [False] * _case_values[1])
        else:
            self.assertEqual(row['running'], _case_values[2])
            self.assertEqual(row['served'], _case_values[3])
            self.assertEqual(row['healthy'], [True] * _case_values[4])
    self.assertEqual(r['availability'], 50.0)


def case_0013(self, _case_values):
    with self.assertRaises(ValueError):
        validate(_case_values[0])


def case_0014(self, _case_values):
    allocation = place([True] * _case_values[0], _case_values[1], 4, 'pack')
    self.assertEqual(allocation, _case_values[2])
    self.assertEqual(sum(allocation), _case_values[3])
    self.assertEqual(allocation[-1], 1)


def case_0015(self, _case_values):
    config = _case_values[0]
    r = {item['name']: item['result'] for item in compare(config)}
    self.assertEqual(set(r), {'Elastic spread', 'Elastic pack', 'Configured', 'Fixed spread'})
    self.assertEqual(r['Configured'], simulate(config))
    self.assertFalse(r['Fixed spread']['config']['autoscale'])
    self.assertTrue(r['Elastic spread']['config']['autoscale'])
    self.assertEqual(r['Elastic pack']['config']['policy'], 'pack')
    self.assertGreaterEqual(r['Elastic spread']['served'], r['Fixed spread']['served'])
    self.assertEqual(r['Elastic spread']['served'], r['Elastic pack']['served'])


def case_0016(self, _case_values):
    allocation = place([True] * _case_values[0], _case_values[1], 4, 'spread')
    self.assertEqual(allocation, _case_values[2])
    self.assertEqual(sum(allocation), _case_values[3])
    self.assertLessEqual(max(allocation) - min(allocation), 1)


def case_0017(self, _case_values):
    config = _case_values[0]
    r = simulate(config)
    loads = [row['demand'] for row in r['timeline']]
    self.assertEqual(r['served'], r['demand'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(loads, [_case_values[1] * (2 if t % 10 >= 7 else 1) for t in range(1, 21)])


def case_0018(self, _case_values):
    config = _case_values[0]
    r = simulate(config)
    loads = [row['demand'] for row in r['timeline']]
    self.assertEqual(r['served'], r['demand'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(loads, [_case_values[1] * t // 20 for t in range(1, 21)])


def case_0019(self, _case_values):
    config = _case_values[0]
    r = simulate(config)
    loads = [row['demand'] for row in r['timeline']]
    self.assertEqual(r['served'], r['demand'])
    self.assertEqual(r['dropped'], 0)
    self.assertTrue(all((0 <= x <= _case_values[1] for x in loads)))
    self.assertEqual(r, simulate(config))


def case_0020(self, _case_values):
    config = _case_values[0]
    r = simulate(config)
    loads = [row['demand'] for row in r['timeline']]
    self.assertEqual(r['served'], r['demand'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(loads, _case_values[1] * 20)


class ConsolidatedRegression(unittest.TestCase):
    """Original test cases, one independently reported result per scenario."""
    pass

register_cases(ConsolidatedRegression, globals(), Path(__file__).with_name("consolidated_cases.json"))
