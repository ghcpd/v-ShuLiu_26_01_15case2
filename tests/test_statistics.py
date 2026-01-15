from __future__ import annotations

import unittest

from app.statistics import summarize_numbers


class TestSummarizeNumbers(unittest.TestCase):
    def test_basic_statistics(self) -> None:
        data = [1, 2, 3, 4]
        result = summarize_numbers(data)
        self.assertEqual(result["count"], 4.0)
        self.assertAlmostEqual(result["mean"], 2.5)
        self.assertEqual(result["min"], 1.0)
        self.assertEqual(result["max"], 4.0)

    def test_empty_sequence(self) -> None:
        result = summarize_numbers([])
        self.assertEqual(result["count"], 0.0)
        self.assertEqual(result["mean"], 0.0)
        self.assertEqual(result["min"], 0.0)
        self.assertEqual(result["max"], 0.0)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
