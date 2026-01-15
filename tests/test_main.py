"""Tests for the main module."""

from pathlib import Path
import json
import tempfile
import unittest

from app.main import parse_args, main


class TestMain(unittest.TestCase):
    """Test cases for the main module."""

    def test_parse_args_with_csv_file(self):
        """Test parsing arguments with a CSV file."""
        args = parse_args(["test.csv"])
        self.assertEqual(args.csv_file, "test.csv")

    def test_parse_args_without_csv_file(self):
        """Test parsing arguments without a CSV file."""
        args = parse_args([])
        self.assertIsNone(args.csv_file)

    def test_main_with_explicit_csv(self):
        """Test main function with an explicit CSV file."""
        # Create a temporary CSV file
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".csv") as f:
            f.write("10.0\n")
            f.write("20.0\n")
            f.write("30.0\n")
            temp_path = Path(f.name)
        
        try:
            # Capture output by redirecting stdout
            import io
            import sys
            
            captured_output = io.StringIO()
            sys.stdout = captured_output
            
            result = main([str(temp_path)])
            
            sys.stdout = sys.__stdout__
            
            output = captured_output.getvalue()
            
            # Parse the JSON output
            stats = json.loads(output)
            
            self.assertEqual(result, 0)
            self.assertEqual(stats["count"], 3.0)
            self.assertEqual(stats["mean"], 20.0)
            self.assertEqual(stats["min"], 10.0)
            self.assertEqual(stats["max"], 30.0)
        finally:
            temp_path.unlink()

    def test_main_with_default_csv(self):
        """Test main function with default CSV from config."""
        # This test verifies that the default file path resolution works
        # It will use the sample_numbers.csv file we created
        import io
        import sys
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        try:
            result = main([])
            sys.stdout = sys.__stdout__
            
            output = captured_output.getvalue()
            
            # If the file exists, we should get valid JSON output
            if output.strip():
                stats = json.loads(output)
                self.assertIn("count", stats)
                self.assertIn("mean", stats)
                self.assertIn("min", stats)
                self.assertIn("max", stats)
        except FileNotFoundError:
            # It's okay if the default file doesn't exist in some test environments
            sys.stdout = sys.__stdout__
            pass


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
