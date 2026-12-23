import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from analyze_results import analyse, percentile  # noqa: E402


class TestAnalyse(unittest.TestCase):
    def test_percentile(self):
        self.assertEqual(percentile(list(range(1, 101)), 95), 95)
        self.assertEqual(percentile([], 95), 0.0)

    def test_analyse_counts_errors(self):
        rows = [{"label": "a", "elapsed": "100", "success": "true"},
                {"label": "a", "elapsed": "300", "success": "false"}]
        stats = analyse(rows)["a"]
        self.assertEqual(stats["samples"], 2)
        self.assertEqual(stats["error_rate_pct"], 50.0)
        self.assertEqual(stats["max_ms"], 300.0)


if __name__ == "__main__":
    unittest.main()
