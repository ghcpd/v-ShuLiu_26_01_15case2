"""Tests for app.utils module."""

import unittest
from pathlib import Path
from app.utils import project_root, load_default_config, round_values


class TestProjectRoot(unittest.TestCase):
    """Test cases for the project_root function."""

    def test_project_root_returns_path(self):
        """Test that project_root returns a Path object."""
        root = project_root()
        self.assertIsInstance(root, Path)

    def test_project_root_contains_app(self):
        """Test that project root contains the app directory."""
        root = project_root()
        app_dir = root / "app"
        self.assertTrue(app_dir.exists(), f"Expected app dir at {app_dir}")

    def test_project_root_contains_config(self):
        """Test that project root contains the config directory."""
        root = project_root()
        config_dir = root / "config"
        self.assertTrue(config_dir.exists(), f"Expected config dir at {config_dir}")


class TestLoadDefaultConfig(unittest.TestCase):
    """Test cases for the load_default_config function."""

    def test_load_config_returns_dict(self):
        """Test that load_default_config returns a dictionary."""
        config = load_default_config()
        self.assertIsInstance(config, dict)

    def test_config_has_expected_keys(self):
        """Test that config contains expected keys."""
        config = load_default_config()
        # These keys should exist in config/settings.json
        self.assertIn("default_input_dir", config)
        self.assertIn("build_output_dir", config)


class TestRoundValues(unittest.TestCase):
    """Test cases for the round_values function."""

    def test_round_values_basic(self):
        """Test basic rounding functionality."""
        stats = {"count": 5.0, "mean": 3.14159, "min": 1.0, "max": 5.0}
        result = round_values(stats, 2)
        
        self.assertEqual(result["mean"], 3.14)
        self.assertEqual(result["count"], 5.0)

    def test_round_values_preserves_non_numeric(self):
        """Test that non-numeric values are preserved."""
        stats = {"count": 5, "label": "test"}
        result = round_values(stats, 2)
        
        self.assertEqual(result["label"], "test")

    def test_round_values_does_not_mutate_original(self):
        """Test that original dict is not mutated."""
        original = {"mean": 3.14159}
        result = round_values(original, 2)
        
        self.assertEqual(original["mean"], 3.14159)
        self.assertEqual(result["mean"], 3.14)


if __name__ == "__main__":
    unittest.main()
