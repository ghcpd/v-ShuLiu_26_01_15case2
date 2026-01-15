"""Unified test entry script for the build pipeline chore task.

This script is already capable of discovering and running tests from the
``tests/`` directory. The maintenance task will ask you to keep or extend
this behavior while you improve the surrounding scripts and configuration.

Behavior requirements (already implemented here and **must be preserved**):

* Can be invoked from the TASK_ROOT directory via ``python run_tests.py``.
* Automatically discovers tests under ``tests/``.
* Prefers ``pytest`` when available; falls back to ``unittest`` otherwise.
* Uses the process exit code to signal success (0) or failure (non-zero).
* Does not print any custom "all tests passed" success banner; rely on the
  chosen test framework's normal output instead.
"""

from __future__ import annotations

import sys
from pathlib import Path


def _run_with_pytest(tests_dir: Path, extra_args: list[str] | None = None) -> int:
    try:
        import pytest  # type: ignore
    except ImportError:  # pragma: no cover - exercised only without pytest
        return -1

    print("Using pytest test runner.")
    args = [str(tests_dir)]
    if extra_args:
        args.extend(extra_args)
    # Let pytest handle discovery and reporting.
    return int(pytest.main(args))


def _run_with_unittest(tests_dir: Path, extra_args: list[str] | None = None) -> int:
    import unittest

    print("Using unittest test runner.")
    if extra_args:
        print(f"(unittest) extra args ignored: {extra_args}")
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(tests_dir))
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str] | None = None) -> int:
    root = Path(__file__).resolve().parent
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))

    tests_dir = root / "tests"

    if not tests_dir.exists():
        print("tests/ directory not found; nothing to run.")
        return 0

    extra_args = list(argv or [])

    # Try pytest first.
    code = _run_with_pytest(tests_dir, extra_args)
    if code >= 0:
        return code

    # Fall back to unittest if pytest is not available.
    return _run_with_unittest(tests_dir, extra_args)


if __name__ == "__main__":  # pragma: no cover - tiny wrapper
    raise SystemExit(main())
