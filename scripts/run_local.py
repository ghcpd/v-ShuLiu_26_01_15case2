"""Ad-hoc local run script (baseline, intentionally messy).

This script demonstrates some of the current maintenance problems:

* It assumes the current working directory is always the project root.
* It hardcodes relative paths instead of using pathlib.
* It mixes concerns of configuration, running the app, and pseudo-build steps.

Your chore task will ask you to design a clearer, more reusable build/run
entry point instead of extending this script further.
"""

import os
import subprocess
import sys


def main() -> int:
    # Very naive current working directory assumption.
    project_root = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(project_root)

    # Hacky attempt to "prepare" the project by creating a build directory.
    build_dir = os.path.join(project_root, "build_artifacts")
    if not os.path.isdir(build_dir):
        os.makedirs(build_dir)

    # Hard-coded data path; this breaks easily if run from another folder.
    data_csv = os.path.join(project_root, "data", "sample_numbers.csv")

    cmd = [sys.executable, "-m", "app.main", data_csv]
    print("Running:", " ".join(cmd))
    # This will fail if cwd is not the project root, because app/main is
    # imported as a module.
    proc = subprocess.run(cmd, cwd=project_root)
    return proc.returncode


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
