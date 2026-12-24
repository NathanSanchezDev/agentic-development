"""Plan review order from an offline snapshot. No repository mutations."""
import argparse
import json
import sys


def inspect(data, stack):
    if not isinstance(data, dict) or set(data) != {"base", "items"}:
        raise ValueError("expected base and items")
    anchor, rows = data["base"], data["items"]
    if not isinstance(anchor, str) or not anchor.strip() or not isinstance(rows, list) or not rows:
        raise ValueError("need a root revision and nonempty queue")
    seen = {anchor}
    numbers = set()
    result = []
    blocked = False
    for row in rows:
        keys = {"pr", "head", "base", "ci_head", "review_head", "review_base", "checks_passed",
                "approved", "conflict_free"}
        if not isinstance(row, dict) or set(row) != keys:
            raise ValueError("incomplete or unexpected fields")
        if type(row["pr"]) is not int or row["pr"] <= 0 or row["pr"] in numbers:
            raise ValueError("invalid or repeated PR")
        numbers.add(row["pr"])
        if any(not isinstance(row[k], str) or not row[k].strip()
               for k in ("base", "head", "ci_head", "review_head", "review_base")):
            raise ValueError("missing revision")
        if row["head"] in seen or row["head"] == row["base"]:
            raise ValueError("duplicate or cyclic head")
        seen.add(row["head"])
        reasons = []
        if row["base"] != anchor:
            reasons.append("base_mismatch")
        if row["head"] != row["ci_head"]:
            reasons.append("stale_ci")
        if (row["head"], row["base"]) != (row["review_head"], row["review_base"]):
            reasons.append("stale_review")
        for flag in ("checks_passed", "approved", "conflict_free"):
            if row[flag] is not True:
                reasons.append("missing_" + flag)
        if stack:
            if blocked:
                reasons.append("parent_blocked")
            anchor = row["head"]
            blocked |= bool(reasons)
        result.append(dict(pr=row["pr"], reasons=reasons))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["stack", "independent"])
    args = parser.parse_args()
    try:
        rows = inspect(json.load(sys.stdin), args.mode == "stack")
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(rows))
    return int(any(item["reasons"] for item in rows))


if __name__ == "__main__":
    raise SystemExit(main())
