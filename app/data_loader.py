from pathlib import Path
from typing import List
import csv


def load_numbers_from_csv(path: Path) -> List[float]:
    """Load a list of numbers from a CSV file with one number per line.

    The business rule is intentionally very simple so the chore task focuses
    on scripts and configuration instead of core logic.
    """
    path = Path(path)
    numbers: List[float] = []
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            try:
                numbers.append(float(row[0]))
            except ValueError:
                # Ignore invalid lines; this is part of the expected behavior.
                continue
    return numbers
