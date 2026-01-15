from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from app.data_loader import load_numbers_from_csv


class TestDataLoader(unittest.TestCase):
    def test_load_numbers_ignores_invalid_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "nums.csv"
            csv_path.write_text("1\n2.5\nbad\n\n3e1\n", encoding="utf-8")
            numbers = load_numbers_from_csv(csv_path)
            self.assertEqual(numbers, [1.0, 2.5, 30.0])

    def test_missing_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_numbers_from_csv(Path("/non/existent/path.csv"))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
