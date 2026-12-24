"""Compare three sequential consumers on synthetic, trusted fixtures."""
import argparse
import json
from pathlib import Path

MODES = ("all", "last", "scoped")


def replay(case, mode):
    if mode not in MODES:
        raise ValueError(mode)
    stock = case["start"].copy()
    seen = set()
    previous = None
    history = []
    for event in case["events"]:
        warehouse, event_id, units = event["warehouse"], event["id"], event["units"]
        key = (warehouse, event_id)
        duplicate = (mode == "last" and key == previous) or (
            mode == "scoped" and key in seen
        )
        if not duplicate:
            stock[warehouse] -= units
        if mode == "scoped":
            seen.add(key)
        previous = key
        history.append(stock.copy())
    return history


def check(case, mode):
    expected = case["expected"]
    if len(expected) != len(case["events"]):
        raise ValueError(f"Missing or extra expectations for {case['name']}")
    actual = replay(case, mode)
    if len(actual) != len(expected):
        return "FAIL missing or extra steps"
    for i, (want, got) in enumerate(zip(expected, actual), 1):
        if want != got:
            return f"FAIL step {i} expected {want}, observed {got}"
    return "PASS"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=(*MODES, "compare"))
    mode = parser.parse_args().mode
    cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf8"))
    if not cases:
        raise ValueError("Empty case suite")
    if mode == "compare":
        print(f"{'case':16} {'all':8} {'last':8} scoped")
        for case in cases:
            row = [check(case, m).split()[0] for m in MODES]
            print(f"{case['name']:16} {row[0]:8} {row[1]:8} {row[2]}")
        return 0

    failed = False
    for case in cases:
        result = check(case, mode)
        print(f"{case['name']:16} {result}")
        failed |= result != "PASS"
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
