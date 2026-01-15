import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from app.utils import get_build_output_dir, load_default_config, project_root


class BuildScriptTests(unittest.TestCase):
    def test_build_script_creates_artifacts_when_skipping_tests(self) -> None:
        root = project_root()
        config = load_default_config()
        build_dir = get_build_output_dir(config)

        if build_dir.exists():
            shutil.rmtree(build_dir)

        cmd = [sys.executable, str(root / "scripts" / "build.py"), "--skip-tests"]
        proc = subprocess.run(
            cmd,
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )

        debug_output = (proc.stdout or "") + (proc.stderr or "")
        self.assertEqual(proc.returncode, 0, msg=debug_output)
        self.assertTrue((build_dir / "app").exists(), msg=debug_output)
        pyc_files = list((build_dir / "app").rglob("*.pyc"))
        self.assertTrue(pyc_files, msg="Expected byte-compiled artifacts in build output.")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
