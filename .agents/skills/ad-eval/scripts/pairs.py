"""Summarize paired behavioral results with an explicit regression veto."""
import argparse
import json
import sys


def summarize(rows, minimum):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty array of paired results")
    counts = dict(wins=0, losses=0, both_pass=0, both_fail=0, unknown=0)
    vetoes = []
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"case", "base", "candidate", "critical"}:
            raise ValueError("expected case, base, candidate, critical")
        key = row["case"]
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("missing or repeated trial key")
        seen.add(key)
        a, b = row["base"], row["candidate"]
        if any(v not in ("pass", "fail", "unknown") for v in (a, b)) or type(row["critical"]) is not bool:
            raise ValueError("invalid outcome or critical flag")
        if row["critical"] and b == "fail":
            vetoes.append(key)
        if "unknown" in (a, b):
            counts["unknown"] += 1
        elif a == b:
            counts["both_" + a] += 1
        else:
            counts["wins" if b == "pass" else "losses"] += 1
    delta = counts["wins"] - counts["losses"]
    if vetoes:
        verdict = "reject"
    elif counts["unknown"]:
        verdict = "incomplete"
    elif delta < minimum:
        verdict = "hold"
    else:
        verdict = "eligible_for_review"
    return dict(pairs=len(rows), **counts, net_wins=delta, critical_failures=vetoes, verdict=verdict)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-net-wins", type=int, default=1)
    args = parser.parse_args()
    if args.min_net_wins < 1:
        parser.error("require at least one net win")
    try:
        report = summarize(json.load(sys.stdin), args.min_net_wins)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(report))
    return int(report["verdict"] != "eligible_for_review")


if __name__ == "__main__":
    raise SystemExit(main())
