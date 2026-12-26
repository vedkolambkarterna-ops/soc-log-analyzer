import unittest
from scenarios import scenarios


class ScenarioTests(unittest.TestCase):
    def test_sample_comparison(self):
        values = list(scenarios().values())
        self.assertEqual([len(x) for x in values], [2, 1, 0])
        self.assertEqual(values[0][-1]["severity"], "high")
