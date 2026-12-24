"""Rank a synthetic, uniformly collected window of aggregated operations."""
import json
import math
from pathlib import Path


def rank(rows):
    results = []
    names = set()
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected at least one aggregate")
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"operation", "count", "total_ms"}:
            raise ValueError("expected operation, count and total_ms")
        name, count, total = row["operation"], row["count"], row["total_ms"]
        if not isinstance(name, str) or not name.strip() or name in names:
            raise ValueError("missing or duplicate operation")
        if type(count) is not int or count <= 0:
            raise ValueError("expected a positive observation count")
        if type(total) not in (int, float) or not math.isfinite(total) or total < 0:
            raise ValueError("expected finite nonnegative milliseconds")
        names.add(name)
        results.append(dict(**row, mean_ms=round(total / count, 3)))
    return sorted(results, key=lambda r: (-r["total_ms"], r["operation"]))


if __name__ == "__main__":
    data = Path(__file__).with_name("operations.json")
    print(json.dumps(rank(json.loads(data.read_text(encoding="utf-8"))), indent=2))
