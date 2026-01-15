"""Tests for app.data_loader module."""

import unittest
import tempfile
from pathlib import Path
from app.data_loader import load_numbers_from_csv


class TestLoadNumbersFromCSV(unittest.TestCase):
    """Test cases for the load_numbers_from_csv function."""

    def test_load_valid_csv(self):
        """Test loading a valid CSV file with numbers."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
            f.write("1.0\n2.5\n3.0\n")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [1.0, 2.5, 3.0])
        finally:
            temp_path.unlink()

    def test_load_empty_csv(self):
        """Test loading an empty CSV file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
            f.write("")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [])
        finally:
            temp_path.unlink()

    def test_skip_invalid_lines(self):
        """Test that invalid lines are skipped."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
            f.write("1.0\ninvalid\n3.0\n")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [1.0, 3.0])
        finally:
            temp_path.unlink()

    def test_file_not_found_raises(self):
        """Test that missing file raises FileNotFoundError."""
        fake_path = Path("nonexistent_file_12345.csv")
        with self.assertRaises(FileNotFoundError):
            load_numbers_from_csv(fake_path)

    def test_skip_empty_lines(self):
        """Test that empty lines are skipped."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
            f.write("1.0\n\n2.0\n\n3.0\n")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [1.0, 2.0, 3.0])
        finally:
            temp_path.unlink()


if __name__ == "__main__":
    unittest.main()
