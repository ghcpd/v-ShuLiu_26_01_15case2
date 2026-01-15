"""Ad-hoc local run script (baseline, intentionally messy).

This script demonstrates some of the current maintenance problems:

* It assumes the current working directory is always the project root.
* It hardcodes relative paths instead of using pathlib.
* It mixes concerns of configuration, running the app, and pseudo-build steps.

Your chore task will ask you to design a clearer, more reusable build/run
entry point instead of extending this script further.
"""

import subprocess
import sys
from pathlib import Path

from app.utils import project_root, default_data_path, get_build_output_dir, ensure_dir


def main() -> int:
    root = project_root()

    # Prepare build directory (lightweight, no compilation here).
    build_dir = ensure_dir(get_build_output_dir({}))

    data_csv = default_data_path()

    cmd = [sys.executable, "-m", "app.main", str(data_csv)]
    print("Running:", " ".join(cmd))
    proc = subprocess.run(cmd, cwd=root)
    return proc.returncode


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
