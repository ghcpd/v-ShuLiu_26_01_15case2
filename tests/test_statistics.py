"""Tests for app.statistics module."""

import unittest
from app.statistics import summarize_numbers


class TestSummarizeNumbers(unittest.TestCase):
    """Test cases for the summarize_numbers function."""

    def test_basic_statistics(self):
        """Test basic statistics computation with known values."""
        values = [1.0, 2.0, 3.0, 4.0, 5.0]
        result = summarize_numbers(values)
        
        self.assertEqual(result["count"], 5.0)
        self.assertEqual(result["mean"], 3.0)
        self.assertEqual(result["min"], 1.0)
        self.assertEqual(result["max"], 5.0)

    def test_empty_list(self):
        """Test that empty list returns zeros."""
        result = summarize_numbers([])
        
        self.assertEqual(result["count"], 0)
        self.assertEqual(result["mean"], 0.0)
        self.assertEqual(result["min"], 0.0)
        self.assertEqual(result["max"], 0.0)

    def test_single_value(self):
        """Test statistics for a single value."""
        result = summarize_numbers([42.5])
        
        self.assertEqual(result["count"], 1.0)
        self.assertEqual(result["mean"], 42.5)
        self.assertEqual(result["min"], 42.5)
        self.assertEqual(result["max"], 42.5)

    def test_negative_values(self):
        """Test statistics with negative values."""
        values = [-5.0, -2.0, 0.0, 3.0, 10.0]
        result = summarize_numbers(values)
        
        self.assertEqual(result["count"], 5.0)
        self.assertAlmostEqual(result["mean"], 1.2, places=5)
        self.assertEqual(result["min"], -5.0)
        self.assertEqual(result["max"], 10.0)

    def test_result_keys(self):
        """Test that result contains exactly the expected keys."""
        result = summarize_numbers([1, 2, 3])
        expected_keys = {"count", "mean", "min", "max"}
        
        self.assertEqual(set(result.keys()), expected_keys)


if __name__ == "__main__":
    unittest.main()
