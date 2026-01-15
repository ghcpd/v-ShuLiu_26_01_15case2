from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path

from app import utils


class TestUtils(unittest.TestCase):
    def test_round_values(self) -> None:
        src = {"count": 3, "mean": 2.33333, "label": "x"}
        rounded = utils.round_values(src, 2)
        self.assertEqual(rounded["count"], 3.0)
        self.assertEqual(rounded["label"], "x")
        self.assertAlmostEqual(rounded["mean"], 2.33)

    def test_default_data_path_with_override_config(self) -> None:
        cfg = {"default_input_dir": "custom", "default_input_file": "file.csv"}
        expected = utils.project_root() / "custom" / "file.csv"
        self.assertEqual(utils.default_data_path(cfg), expected)

    def test_load_default_config_env_override(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            cfg_path = Path(tmpdir) / "cfg.json"
            sample_cfg = {"round_digits": 4}
            cfg_path.write_text(json.dumps(sample_cfg), encoding="utf-8")
            os.environ[utils.CONFIG_ENV_VAR] = str(cfg_path)
            try:
                cfg = utils.load_default_config()
            finally:
                os.environ.pop(utils.CONFIG_ENV_VAR, None)
            self.assertEqual(cfg, sample_cfg)

    def test_get_build_output_dir(self) -> None:
        cfg = {"build_output_dir": "artifacts"}
        expected = utils.project_root() / "artifacts"
        self.assertEqual(utils.get_build_output_dir(cfg), expected)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
