"""Tests for the utils module."""

from pathlib import Path
import unittest

from app.utils import project_root, load_default_config, round_values


class TestUtils(unittest.TestCase):
    """Test cases for utility functions."""

    def test_project_root_returns_path(self):
        """Test that project_root returns a valid Path object."""
        root = project_root()
        self.assertIsInstance(root, Path)
        self.assertTrue(root.exists())
        self.assertTrue(root.is_dir())

    def test_project_root_has_expected_structure(self):
        """Test that project root contains expected directories."""
        root = project_root()
        
        # Check for key project directories
        self.assertTrue((root / "app").exists())
        self.assertTrue((root / "config").exists())
        self.assertTrue((root / "tests").exists())
        self.assertTrue((root / "scripts").exists())

    def test_load_default_config_returns_dict(self):
        """Test that load_default_config returns a dictionary."""
        config = load_default_config()
        self.assertIsInstance(config, dict)

    def test_load_default_config_has_expected_keys(self):
        """Test that config has expected keys."""
        config = load_default_config()
        
        # Check for key configuration values
        self.assertIn("default_input_dir", config)
        self.assertIn("default_input_file", config)
        self.assertIn("round_digits", config)
        self.assertIn("build_output_dir", config)

    def test_round_values_with_floats(self):
        """Test rounding numeric values in a dictionary."""
        stats = {
            "count": 3.0,
            "mean": 20.456789,
            "min": 10.123456,
            "max": 30.987654,
        }
        
        rounded = round_values(stats, 2)
        
        self.assertEqual(rounded["count"], 3.0)
        self.assertEqual(rounded["mean"], 20.46)
        self.assertEqual(rounded["min"], 10.12)
        self.assertEqual(rounded["max"], 30.99)

    def test_round_values_with_mixed_types(self):
        """Test rounding with mixed value types."""
        data = {
            "number": 12.3456,
            "text": "hello",
            "integer": 42,
        }
        
        rounded = round_values(data, 2)
        
        self.assertEqual(rounded["number"], 12.35)
        self.assertEqual(rounded["text"], "hello")
        self.assertEqual(rounded["integer"], 42.0)

    def test_round_values_does_not_modify_original(self):
        """Test that round_values returns a new dictionary."""
        original = {"value": 12.3456}
        rounded = round_values(original, 2)
        
        self.assertIsNot(rounded, original)
        self.assertEqual(original["value"], 12.3456)
        self.assertEqual(rounded["value"], 12.35)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
