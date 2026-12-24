"""Generate a bounded retry corpus or check observed histories on stdin."""
import argparse
import itertools
import json
import sys

INITIAL = {"west": 10, "east": 10}
ALPHABET = (("west", "A", 2), ("west", "B", 1), ("east", "A", 2))


def cases(depth):
    for n in range(depth + 1):
        for i, events in enumerate(itertools.product(ALPHABET, repeat=n)):
            yield {
                "name": f"{n}-{i}",
                "start": INITIAL.copy(),
                "events": [dict(warehouse=w, id=k, units=u) for w, k, u in events],
            }


def expected(case, step):
    # Recompute from the prefix, independently of the consumer's incremental state.
    deliveries = {(e["warehouse"], e["id"], e["units"]) for e in case["events"][:step]}
    return {w: start - sum(q for place, _, q in deliveries if place == w)
            for w, start in INITIAL.items()}


def check(depth, stream):
    count = 0
    first = None
    for count, case in enumerate(cases(depth), 1):
        row = json.loads(next(stream, "null"))
        if not isinstance(row, dict) or row.get("name") != case["name"]:
            raise ValueError(f"missing or unordered result for {case['name']}")
        history = row.get("history")
        if not isinstance(history, list) or len(history) != len(case["events"]):
            raise ValueError("expected one snapshot per delivery")
        for step, observed in enumerate(history, 1):
            if not isinstance(observed, dict) or any(type(v) is not int for v in observed.values()):
                raise ValueError("invalid stock snapshot")
            want = expected(case, step)
            if first is None and observed != want:
                first = dict(case=case["name"], prefix=case["events"][:step],
                             expected=want, observed=observed)
    if next(stream, None) is not None:
        raise ValueError("extra results")
    print(json.dumps(dict(checked=count, first_failure=first)))
    return int(first is not None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["generate", "check"])
    parser.add_argument("--depth", type=int, choices=range(1, 8), default=4)
    args = parser.parse_args()
    if args.action == "generate":
        for case in cases(args.depth):
            print(json.dumps(case))
        return 0
    try:
        return check(args.depth, sys.stdin)
    except ValueError as exc:
        print(f"incomplete observation: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
