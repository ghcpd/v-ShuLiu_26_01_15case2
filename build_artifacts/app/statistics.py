from typing import Iterable, Dict


def summarize_numbers(values: Iterable[float]) -> Dict[str, float]:
    """Return basic statistics for a sequence of numbers.

    The public behavior of this function must remain stable: given the
    same list of numbers, it should return the same result structure and
    numeric values (within normal floating point rules).
    """
    values = list(values)
    if not values:
        return {"count": 0, "mean": 0.0, "min": 0.0, "max": 0.0}

    total = sum(values)
    count = len(values)
    mean = total / count
    return {
        "count": float(count),
        "mean": float(mean),
        "min": float(min(values)),
        "max": float(max(values)),
    }
