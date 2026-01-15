from __future__ import annotations

import argparse
import compileall
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.utils import get_build_output_dir, load_default_config, project_root


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build and test orchestration for the project.",
    )
    parser.add_argument(
        "--skip-tests",
        action="store_true",
        help="Skip running the unified test suite.",
    )
    parser.add_argument(
        "--skip-compile",
        action="store_true",
        help="Skip byte-compiling sources into the build output directory.",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Remove previous build artifacts before building.",
    )
    return parser.parse_args(argv)


def prepare_build_dir(build_dir: Path, clean: bool) -> None:
    if clean and build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir(parents=True, exist_ok=True)


def copy_sources_to_build(app_dir: Path, target_dir: Path) -> None:
    if target_dir.exists():
        shutil.rmtree(target_dir)
    shutil.copytree(
        app_dir,
        target_dir,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )


def byte_compile_app(target_dir: Path) -> bool:
    return bool(compileall.compile_dir(str(target_dir), force=True, quiet=1))


def run_tests(root: Path) -> int:
    cmd = [sys.executable, str(root / "run_tests.py")]
    proc = subprocess.run(cmd, cwd=str(root))
    return proc.returncode


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    config = load_default_config()
    root = project_root()
    app_dir = root / "app"
    build_dir = get_build_output_dir(config)
    target_app_dir = build_dir / "app"

    prepare_build_dir(build_dir, args.clean)

    if not args.skip_compile:
        copy_sources_to_build(app_dir, target_app_dir)
        compiled_ok = byte_compile_app(target_app_dir)
        if not compiled_ok:
            print("Byte-compilation failed.")
            return 1

    if args.skip_tests:
        return 0

    return run_tests(root)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
