"""Tests for the data_loader module."""

from pathlib import Path
import tempfile
import unittest

from app.data_loader import load_numbers_from_csv


class TestDataLoader(unittest.TestCase):
    """Test cases for load_numbers_from_csv function."""

    def test_load_valid_csv(self):
        """Test loading a valid CSV file with numbers."""
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".csv") as f:
            f.write("10.5\n")
            f.write("20.3\n")
            f.write("15.7\n")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [10.5, 20.3, 15.7])
        finally:
            temp_path.unlink()

    def test_load_csv_with_empty_lines(self):
        """Test loading a CSV file with empty lines."""
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".csv") as f:
            f.write("10.5\n")
            f.write("\n")
            f.write("20.3\n")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [10.5, 20.3])
        finally:
            temp_path.unlink()

    def test_load_csv_with_invalid_values(self):
        """Test loading a CSV file with some invalid values."""
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".csv") as f:
            f.write("10.5\n")
            f.write("invalid\n")
            f.write("20.3\n")
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [10.5, 20.3])
        finally:
            temp_path.unlink()

    def test_load_nonexistent_file(self):
        """Test loading a file that doesn't exist."""
        with self.assertRaises(FileNotFoundError):
            load_numbers_from_csv(Path("nonexistent_file.csv"))

    def test_load_empty_csv(self):
        """Test loading an empty CSV file."""
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".csv") as f:
            temp_path = Path(f.name)
        
        try:
            numbers = load_numbers_from_csv(temp_path)
            self.assertEqual(numbers, [])
        finally:
            temp_path.unlink()


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
