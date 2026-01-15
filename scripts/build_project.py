"""Outdated build script with several maintenance issues.

Current problems (to be addressed by the chore task, not by this file):

* It assumes that compilation is the only useful "build" step.
* It hardcodes paths relative to this file and ignores configuration.
* It does not expose a clear command-line interface for CI or new developers.
* It does not run tests, even though tests are supposed to be part of the
  build pipeline.

The goal of the exercise is to design a cleaner build orchestration layer,
not to inject complex logic into this legacy script itself.
"""

from __future__ import annotations

import compileall
from pathlib import Path

from app.utils import get_build_output_dir, ensure_dir, project_root


def build() -> bool:
    """
    Legacy build helper: byte-compile the ``app/`` package in-place.

    For a fuller build + test pipeline, prefer ``scripts/build.py``.
    """
    root = project_root()
    app_dir = root / "app"
    build_dir = ensure_dir(get_build_output_dir({}))

    # Very naive "build": just byte-compile the app package.
    success = compileall.compile_dir(str(app_dir), force=True, quiet=1)
    return bool(success)


if __name__ == "__main__":  # pragma: no cover
    ok = build()
    raise SystemExit(0 if ok else 1)
