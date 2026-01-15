import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from app.statistics import summarize_numbers
from app.utils import round_values


class StatisticsTests(unittest.TestCase):
    def test_summarize_numbers_returns_expected_values(self) -> None:
        stats = summarize_numbers([1, 2, 3, 4])
        self.assertEqual(stats["count"], 4.0)
        self.assertEqual(stats["min"], 1.0)
        self.assertEqual(stats["max"], 4.0)
        self.assertAlmostEqual(stats["mean"], 2.5)

    def test_round_values_leaves_non_numbers(self) -> None:
        stats = {"count": 3, "mean": 2.3456, "note": "keep"}
        rounded = round_values(stats, 2)
        self.assertEqual(rounded["note"], "keep")
        self.assertEqual(rounded["count"], 3.0)
        self.assertAlmostEqual(rounded["mean"], 2.35)


class MainIntegrationTests(unittest.TestCase):
    def test_main_outputs_json_for_custom_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "numbers.csv"
            csv_path.write_text("1\n2\n3\n4\n", encoding="utf-8")

            cmd = [sys.executable, "-m", "app.main", str(csv_path)]
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            output = proc.stdout.strip()
            self.assertTrue(output, "Expected JSON output from app.main")

            data = json.loads(output)
            self.assertEqual(data["count"], 4.0)
            self.assertAlmostEqual(data["mean"], 2.5)
            self.assertEqual(data["min"], 1.0)
            self.assertEqual(data["max"], 4.0)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
