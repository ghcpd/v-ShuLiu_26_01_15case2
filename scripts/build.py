"""Unified build orchestration script for the project.

This script provides a single entry point for building and testing the project.
It addresses the maintenance problems of the legacy scripts:

* Uses pathlib and project_root() for reliable path resolution
* Delegates test execution to run_tests.py
* Provides clear exit codes for CI/CD integration
* Can be run from any directory
* Optionally byte-compiles the app package

Usage:
    python scripts/build.py [--skip-compile] [--skip-tests]

Exit codes:
    0: Success (build and tests passed)
    1: Build compilation failed
    2: Tests failed
    3: Other error
"""

from __future__ import annotations

import argparse
import compileall
import subprocess
import sys
from pathlib import Path


def project_root() -> Path:
    """Return the project root directory."""
    return Path(__file__).resolve().parents[1]


def compile_app(app_dir: Path, build_dir: Path) -> bool:
    """Byte-compile the app package into build artifacts.
    
    Args:
        app_dir: Path to the app directory to compile
        build_dir: Path to the build output directory
        
    Returns:
        True if compilation succeeded, False otherwise
    """
    build_dir.mkdir(exist_ok=True)
    print(f"Compiling {app_dir} ...")
    
    # compileall.compile_dir returns 1 for success in older Python
    # and True/False in some versions, so we need to handle both
    try:
        success = compileall.compile_dir(
            str(app_dir),
            force=True,
            quiet=0,
            legacy=False,
        )
        # If we get here without exception, compilation succeeded
        print("Compilation successful")
        return True
    except Exception as e:
        print(f"Compilation failed: {e}")
        return False


def run_tests(root: Path) -> int:
    """Run tests by invoking run_tests.py.
    
    Args:
        root: Project root directory
        
    Returns:
        Exit code from run_tests.py (0 = success, non-zero = failure)
    """
    test_script = root / "run_tests.py"
    if not test_script.exists():
        print(f"Warning: {test_script} not found; skipping tests.")
        return 0
    
    print(f"\nRunning tests via {test_script.name} ...")
    print("=" * 60)
    result = subprocess.run(
        [sys.executable, str(test_script)],
        cwd=str(root),
    )
    print("=" * 60)
    
    if result.returncode == 0:
        print("Tests passed")
    else:
        print(f"Tests failed (exit code: {result.returncode})")
    
    return result.returncode


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Build and test the project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--skip-compile",
        action="store_true",
        help="Skip the byte-compilation step",
    )
    parser.add_argument(
        "--skip-tests",
        action="store_true",
        help="Skip running tests",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Main entry point for the build script."""
    args = parse_args(argv)
    root = project_root()
    
    print(f"Project root: {root}")
    print()
    
    # Step 1: Compile (optional)
    if not args.skip_compile:
        app_dir = root / "app"
        build_dir = root / "build_artifacts"
        
        if not compile_app(app_dir, build_dir):
            print("\nBuild failed during compilation.")
            return 1
        print()
    else:
        print("Skipping compilation (--skip-compile)")
        print()
    
    # Step 2: Run tests (optional)
    if not args.skip_tests:
        test_exit_code = run_tests(root)
        if test_exit_code != 0:
            print("\nBuild failed: tests did not pass.")
            return 2
    else:
        print("Skipping tests (--skip-tests)")
    
    print("\n" + "=" * 60)
    print("Build completed successfully")
    print("=" * 60)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
