from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from app.utils import get_build_output_dir, ensure_dir, project_root
from scripts import build as build_mod


class TestBuildScript(unittest.TestCase):
    def test_prepare_build_artifacts_creates_output(self) -> None:
        ok = build_mod.prepare_build_artifacts(force=True)
        self.assertTrue(ok)
        build_dir = get_build_output_dir({})
        self.assertTrue(build_dir.exists())
        # Expect compiled files under build/app
        compiled_candidates = list((build_dir / "app").rglob("*.pyc"))
        self.assertTrue(compiled_candidates)

    def test_build_script_skip_tests_subprocess(self) -> None:
        root = project_root()
        cmd = [sys.executable, str(root / "scripts" / "build.py"), "--skip-tests"]
        proc = subprocess.run(cmd, cwd=root)
        self.assertEqual(proc.returncode, 0)

    def test_normalize_extra_args(self) -> None:
        self.assertEqual(build_mod._normalize_extra_args(["--", "-k", "x"]), ["-k", "x"])
        self.assertEqual(build_mod._normalize_extra_args([]), [])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
