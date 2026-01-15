from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from app import main as app_main


class TestMainCLI(unittest.TestCase):
    def _run_main_and_capture(self, argv: list[str]) -> dict:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = app_main.main(argv)
        output = buf.getvalue().strip()
        self.assertEqual(code, 0)
        return json.loads(output)

    def test_main_with_explicit_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "data.csv"
            csv_path.write_text("1\n2\n3\n", encoding="utf-8")
            result = self._run_main_and_capture([str(csv_path)])
        self.assertEqual(result["count"], 3.0)
        self.assertAlmostEqual(result["mean"], 2.0)
        self.assertEqual(result["min"], 1.0)
        self.assertEqual(result["max"], 3.0)

    def test_main_with_default_config_path(self) -> None:
        # Uses config/settings.json and data/sample_numbers.csv
        result = self._run_main_and_capture([])
        # Basic sanity: keys exist and rounding applied
        self.assertIn("count", result)
        self.assertIn("mean", result)
        # round_digits default is 2, so ensure we're not seeing long floats
        mean_str = f"{result['mean']}"
        decimals = len(mean_str.split(".")[-1]) if "." in mean_str else 0
        self.assertLessEqual(decimals, 4)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
