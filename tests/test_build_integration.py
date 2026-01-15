"""Integration tests for the build script and orchestration."""

from pathlib import Path
import subprocess
import sys
import unittest


class TestBuildScript(unittest.TestCase):
    """Test cases for the build.py orchestration script."""

    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.project_root = Path(__file__).resolve().parents[1]
        cls.build_script = cls.project_root / "scripts" / "build.py"

    def test_build_script_exists(self):
        """Test that the build script exists."""
        self.assertTrue(self.build_script.exists())
        self.assertTrue(self.build_script.is_file())

    def test_build_script_can_skip_compile(self):
        """Test that build script can skip compilation."""
        result = subprocess.run(
            [sys.executable, str(self.build_script), "--skip-compile", "--skip-tests"],
            cwd=str(self.project_root),
            capture_output=True,
            text=True,
        )
        
        # Should succeed with skip flags
        self.assertEqual(result.returncode, 0)
        self.assertIn("Skipping compilation", result.stdout)
        self.assertIn("Skipping tests", result.stdout)

    def test_build_script_runs_with_compile_only(self):
        """Test that build script can compile without tests."""
        result = subprocess.run(
            [sys.executable, str(self.build_script), "--skip-tests"],
            cwd=str(self.project_root),
            capture_output=True,
            text=True,
        )
        
        # Debug output
        if result.returncode != 0:
            print(f"\nSTDOUT:\n{result.stdout}")
            print(f"\nSTDERR:\n{result.stderr}")
        
        # Should succeed
        self.assertEqual(result.returncode, 0)
        self.assertIn("Compiling", result.stdout)


class TestRunTestsScript(unittest.TestCase):
    """Test cases for the run_tests.py script."""

    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.project_root = Path(__file__).resolve().parents[1]
        cls.test_script = cls.project_root / "run_tests.py"

    def test_run_tests_script_exists(self):
        """Test that the run_tests.py script exists."""
        self.assertTrue(self.test_script.exists())
        self.assertTrue(self.test_script.is_file())


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
