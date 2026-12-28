import json
import unittest
from pathlib import Path

from scenarios import scenarios


class ScenarioTests(unittest.TestCase):
    def test_sample_comparison(self):
        values = list(scenarios().values())
        self.assertEqual([len(x) for x in values], [2, 1, 0])
        self.assertEqual(values[0][-1]["severity"], "high")

    def test_published_results_match_detector(self):
        path = Path(__file__).with_name("results.json")
        published = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(published, scenarios(), "Review changes before refreshing results.json")
