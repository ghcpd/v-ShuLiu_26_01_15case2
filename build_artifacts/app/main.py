from __future__ import annotations

from pathlib import Path
from typing import List, Optional
import argparse
import json

from .data_loader import load_numbers_from_csv
from .statistics import summarize_numbers
from .utils import project_root, load_default_config, round_values


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute simple statistics for a CSV file with one number per line.",
    )
    parser.add_argument(
        "csv_file",
        nargs="?",
        help="Path to the CSV file. If omitted, uses the default from config/settings.json.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    config = load_default_config()

    csv_path: Path
    if args.csv_file:
        csv_path = Path(args.csv_file)
    else:
        default_dir = config.get("default_input_dir", "data")
        default_file = config.get("default_input_file", "numbers.csv")
        csv_path = project_root() / default_dir / default_file

    stats = summarize_numbers(load_numbers_from_csv(csv_path))
    digits = int(config.get("round_digits", 2))
    rounded = round_values(stats, digits)
    print(json.dumps(rounded, sort_keys=True))
    return 0


if __name__ == "__main__":  # pragma: no cover - tiny convenience wrapper
    raise SystemExit(main())
