"""Tests for the statistics module."""

import unittest

from app.statistics import summarize_numbers


class TestStatistics(unittest.TestCase):
    """Test cases for summarize_numbers function."""

    def test_summarize_basic_numbers(self):
        """Test basic statistics computation."""
        values = [10.0, 20.0, 30.0]
        result = summarize_numbers(values)
        
        self.assertEqual(result["count"], 3.0)
        self.assertEqual(result["mean"], 20.0)
        self.assertEqual(result["min"], 10.0)
        self.assertEqual(result["max"], 30.0)

    def test_summarize_single_value(self):
        """Test statistics with a single value."""
        values = [42.0]
        result = summarize_numbers(values)
        
        self.assertEqual(result["count"], 1.0)
        self.assertEqual(result["mean"], 42.0)
        self.assertEqual(result["min"], 42.0)
        self.assertEqual(result["max"], 42.0)

    def test_summarize_empty_list(self):
        """Test statistics with an empty list."""
        values = []
        result = summarize_numbers(values)
        
        self.assertEqual(result["count"], 0)
        self.assertEqual(result["mean"], 0.0)
        self.assertEqual(result["min"], 0.0)
        self.assertEqual(result["max"], 0.0)

    def test_summarize_negative_numbers(self):
        """Test statistics with negative numbers."""
        values = [-10.0, -5.0, 5.0, 10.0]
        result = summarize_numbers(values)
        
        self.assertEqual(result["count"], 4.0)
        self.assertEqual(result["mean"], 0.0)
        self.assertEqual(result["min"], -10.0)
        self.assertEqual(result["max"], 10.0)

    def test_summarize_result_stability(self):
        """Test that the same input produces the same output."""
        values = [1.5, 2.5, 3.5, 4.5]
        result1 = summarize_numbers(values)
        result2 = summarize_numbers(values)
        
        self.assertEqual(result1, result2)

    def test_summarize_decimal_precision(self):
        """Test statistics with decimal numbers."""
        values = [10.123, 20.456, 30.789]
        result = summarize_numbers(values)
        
        self.assertAlmostEqual(result["mean"], 20.456, places=3)
        self.assertEqual(result["min"], 10.123)
        self.assertEqual(result["max"], 30.789)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
