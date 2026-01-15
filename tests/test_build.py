"""Tests for build orchestration scripts."""

import unittest
import subprocess
import sys
from pathlib import Path


def project_root() -> Path:
    """Return the project root directory."""
    return Path(__file__).resolve().parents[1]


class TestBuildScript(unittest.TestCase):
    """Test cases for the build.py script."""

    def test_build_script_exists(self):
        """Test that build.py script exists."""
        build_script = project_root() / "scripts" / "build.py"
        self.assertTrue(build_script.exists(), f"Expected {build_script} to exist")

    def test_build_script_help(self):
        """Test that build.py --help runs successfully."""
        build_script = project_root() / "scripts" / "build.py"
        result = subprocess.run(
            [sys.executable, str(build_script), "--help"],
            capture_output=True,
            text=True,
            cwd=str(project_root()),
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("--skip-tests", result.stdout)
        self.assertIn("--clean", result.stdout)

    def test_build_skip_tests_runs(self):
        """Test that build.py --skip-tests runs successfully."""
        build_script = project_root() / "scripts" / "build.py"
        result = subprocess.run(
            [sys.executable, str(build_script), "--skip-tests"],
            capture_output=True,
            text=True,
            cwd=str(project_root()),
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Build completed successfully", result.stdout)


class TestRunTestsScript(unittest.TestCase):
    """Test cases for the run_tests.py script."""

    def test_run_tests_script_exists(self):
        """Test that run_tests.py script exists at project root."""
        run_tests_script = project_root() / "run_tests.py"
        self.assertTrue(run_tests_script.exists(), f"Expected {run_tests_script} to exist")


if __name__ == "__main__":
    unittest.main()
