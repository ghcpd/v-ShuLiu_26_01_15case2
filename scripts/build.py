from __future__ import annotations

"""
Clean build orchestration script.

Responsibilities:
- Prepare build artifacts (copy sources to build output dir and byte-compile).
- Delegate test execution to the unified ``run_tests.py`` when not skipped.
- Provide clear exit codes for CI/local workflows.
"""

import argparse
import compileall
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable

# Ensure project root is importable when invoked as a script from scripts/.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.utils import (
    project_root,
    load_default_config,
    get_build_output_dir,
    ensure_dir,
)


def _copy_tree(src: Path, dest: Path) -> None:
    """Copy a directory tree, replacing the destination if it exists."""
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(
        src,
        dest,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
    )


def prepare_build_artifacts(force: bool = False, config: dict | None = None) -> bool:
    """Copy sources to the build directory and byte-compile them."""
    cfg = config or load_default_config()
    root = project_root()
    build_dir = ensure_dir(get_build_output_dir(cfg))

    app_src = root / "app"
    app_dest = build_dir / "app"
    _copy_tree(app_src, app_dest)

    # Optionally copy config for running artifacts elsewhere.
    config_src = root / "config"
    if config_src.exists():
        _copy_tree(config_src, build_dir / "config")

    success = compileall.compile_dir(str(app_dest), force=force, quiet=1)
    return bool(success)


def run_tests_via_entry(extra_args: Iterable[str] | None = None) -> int:
    """Invoke the unified run_tests.py script in a subprocess and return its code."""
    root = project_root()
    run_tests_py = root / "run_tests.py"
    cmd = [sys.executable, str(run_tests_py)]
    if extra_args:
        cmd.extend(extra_args)
    proc = subprocess.run(cmd, cwd=root)
    return int(proc.returncode)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build and test orchestrator")
    parser.add_argument(
        "--skip-tests",
        action="store_true",
        help="Skip running tests after building",
    )
    parser.add_argument(
        "--tests-only",
        action="store_true",
        help="Run tests only (no build step)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force recompilation when preparing build artifacts",
    )
    parser.add_argument(
        "extra_test_args",
        nargs=argparse.REMAINDER,
        help=(
            "Arguments passed through to run_tests.py (and pytest if used). "
            "Prefix with -- to separate, e.g.: scripts/build.py -- -k test_something"
        ),
    )
    return parser.parse_args(argv)


def _normalize_extra_args(extra: Iterable[str] | None) -> list[str]:
    if not extra:
        return []
    extra = list(extra)
    if extra and extra[0] == "--":
        extra = extra[1:]
    return extra


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    extra_args = _normalize_extra_args(args.extra_test_args)

    if args.tests_only and not args.skip_tests:
        # Tests-only mode: bypass build, just run tests.
        return run_tests_via_entry(extra_args)

    # Normal build flow.
    print("Preparing build artifacts...")
    build_ok = prepare_build_artifacts(force=args.force)
    if not build_ok:
        print("Build artifacts preparation failed.")
        return 1

    if args.skip_tests:
        print("Tests skipped by flag.")
        return 0

    print("Running tests via run_tests.py ...")
    test_code = run_tests_via_entry(extra_args)
    return test_code


if __name__ == "__main__":  # pragma: no cover - small wrapper
    raise SystemExit(main())
