"""Measure two tool responses to the same replay without making model calls."""
import argparse
import json
import sys

from pilot import REPLAY, SKILLS, run

CHECKER = SKILLS / "ad-verify/scripts/explore.py"


def encode(value):
    return json.dumps(value, separators=(",", ":"), sort_keys=True).encode("utf-8")


def describe(corpus, histories):
    """Build a verbose trace with a direct, per-warehouse reference calculation."""
    traces = []
    first = None
    for raw_case, raw_result in zip(corpus.splitlines(), histories.splitlines(), strict=True):
        case, result = json.loads(raw_case), json.loads(raw_result)
        if case["name"] != result["name"]:
            raise ValueError("result does not match input")
        balance = case["start"].copy()
        seen = {name: set() for name in balance}
        expected = []
        for step, (event, got) in enumerate(zip(case["events"], result["history"], strict=True), 1):
            warehouse, key = event["warehouse"], event["id"]
            if key not in seen[warehouse]:
                seen[warehouse].add(key)
                balance[warehouse] -= event["units"]
            expected.append(balance.copy())
            if first is None and got != balance:
                first = dict(case=case["name"], prefix=case["events"][:step],
                             expected=balance.copy(), observed=got)
        traces.append(dict(**case, expected=expected, observed=result["history"]))
    if not traces:
        raise ValueError("no results")
    return traces, {"checked": len(traces), "first_failure": first}


def compare(mode, depth):
    args = ("--depth", str(depth))
    corpus = run(CHECKER, "generate", *args)
    histories = run(REPLAY / "stream.py", mode, data=corpus)
    traces, reference = describe(corpus, histories)
    compact = json.loads(run(CHECKER, "check", *args, data=histories, codes=(0, 1)))
    if reference != compact:
        raise ValueError("the compact response changed the diagnostic answer")
    if (compact["first_failure"] is None) != (mode == "scoped"):
        raise ValueError(f"unexpected control outcome for {mode}")
    return traces, compact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, choices=range(3, 8), default=4)
    parser.add_argument("--mode", choices=("last", "scoped"), help="select one consumer")
    parser.add_argument("--response", choices=("full", "compact"),
                        help="emit the exact payload for one consumer instead of metrics")
    args = parser.parse_args()
    if args.response and not args.mode:
        parser.error("--response requires --mode")
    for mode in ([args.mode] if args.mode else ["last", "scoped"]):
        traces, compact = compare(mode, args.depth)
        if args.response:
            sys.stdout.buffer.write(encode(traces if args.response == "full" else compact))
            return
        print(json.dumps(dict(mode=mode, depth=args.depth, full_bytes=len(encode(traces)),
                              compact_bytes=len(encode(compact)), answer=compact)))


if __name__ == "__main__":
    main()
