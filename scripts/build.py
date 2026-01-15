"""Unified build orchestration script for the project.

This script provides a clean, reproducible build + test workflow that:
- Does not rely on the current working directory (uses pathlib)
- Prepares build artifacts when needed
- Runs tests via run_tests.py
- Returns meaningful exit codes for CI integration

Usage:
    python scripts/build.py [--skip-tests] [--clean]

Options:
    --skip-tests    Skip running tests after build
    --clean         Clean build artifacts before building
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import compileall
from pathlib import Path


def project_root() -> Path:
    """Return the project root directory."""
    return Path(__file__).resolve().parents[1]


def load_config() -> dict:
    """Load configuration from config/settings.json."""
    import json
    config_path = project_root() / "config" / "settings.json"
    if not config_path.exists():
        return {}
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def clean_build_artifacts(build_dir: Path) -> None:
    """Remove existing build artifacts."""
    if build_dir.exists():
        print(f"Cleaning build directory: {build_dir}")
        shutil.rmtree(build_dir)


def compile_app(app_dir: Path, build_dir: Path) -> bool:
    """Byte-compile the app package into the build directory.
    
    Returns True on success, False on failure.
    """
    build_dir.mkdir(parents=True, exist_ok=True)
    print(f"Compiling {app_dir} -> {build_dir}")
    
    success = compileall.compile_dir(str(app_dir), force=True, quiet=1)
    return bool(success)


def run_tests(root: Path) -> int:
    """Run tests via the unified run_tests.py entry point.
    
    Returns the exit code from the test runner.
    """
    run_tests_script = root / "run_tests.py"
    
    if not run_tests_script.exists():
        print(f"Error: {run_tests_script} not found")
        return 1
    
    print(f"Running tests via {run_tests_script}")
    result = subprocess.run(
        [sys.executable, str(run_tests_script)],
        cwd=str(root),
    )
    return result.returncode


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Build orchestration script for the project.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python scripts/build.py           # Full build + test
    python scripts/build.py --clean   # Clean build + test
    python scripts/build.py --skip-tests  # Build only, no tests
""",
    )
    parser.add_argument(
        "--skip-tests",
        action="store_true",
        help="Skip running tests after build",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Clean build artifacts before building",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Main entry point for the build script.
    
    Returns:
        0 on success (build and tests pass)
        1 on build failure
        2 on test failure
    """
    args = parse_args(argv)
    root = project_root()
    config = load_config()
    
    app_dir = root / "app"
    build_output = config.get("build_output_dir", "build_artifacts")
    build_dir = root / build_output
    
    print(f"Project root: {root}")
    print(f"Build output: {build_dir}")
    print()
    
    # Step 1: Clean if requested
    if args.clean:
        clean_build_artifacts(build_dir)
    
    # Step 2: Compile the app
    print("=== Build Phase ===")
    if not compile_app(app_dir, build_dir):
        print("Build failed!")
        return 1
    print("Build completed successfully.")
    print()
    
    # Step 3: Run tests (unless skipped)
    if args.skip_tests:
        print("Tests skipped (--skip-tests flag).")
        return 0
    
    print("=== Test Phase ===")
    test_result = run_tests(root)
    if test_result != 0:
        print(f"Tests failed with exit code {test_result}")
        return 2
    
    print()
    print("Build and tests completed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
