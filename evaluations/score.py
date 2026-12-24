"""Compare a procedure enabled and disabled against a frozen trial inventory."""
import argparse
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def index(rows, fields):
    require(isinstance(rows, list), "expected an array")
    result = {}
    for row in rows:
        require(isinstance(row, dict) and set(row) == fields, "unexpected row fields")
        key = row["id"]
        require(isinstance(key, str) and key.strip() and key not in result, "bad or duplicate id")
        result[key] = row
    return result


def score(manifest, observations):
    tasks = index(manifest, {"id", "should_trigger", "critical"})
    runs = index(observations, {"id", "off", "on", "triggered"})
    require(runs.keys() <= tasks.keys(), "unplanned trial")
    require(all(type(t[k]) is bool for t in tasks.values()
                for k in ("critical", "should_trigger")), "expected boolean manifest flags")
    require({t["should_trigger"] for t in tasks.values()} == {True, False},
            "include matching and unrelated tasks")
    report = {k: [] for k in ("wins", "losses", "both_fail", "both_pass",
                              "false_activations", "missed_activations",
                              "unknown", "critical_failures")}
    for key, task in tasks.items():
        if key not in runs:
            report["unknown"].append(key)
            continue
        row = runs[key]
        off, on, fired = row["off"], row["on"], row["triggered"]
        require(all(v is None or type(v) is bool for v in (off, on, fired)),
                "results must be boolean or null")
        if task["critical"] and on is False:
            report["critical_failures"].append(key)
        if fired is not None and fired != task["should_trigger"]:
            report["false_activations" if fired else "missed_activations"].append(key)
        if None in (off, on, fired):
            report["unknown"].append(key)
        if None not in (off, on):
            if off == on:
                bucket = "both_pass" if on else "both_fail"
            else:
                bucket = "wins" if on else "losses"
            report[bucket].append(key)
    if report["critical_failures"]:
        decision = "reject"
    elif report["unknown"]:
        decision = "incomplete"
    elif any(report[k] for k in ("false_activations", "missed_activations", "losses", "both_fail")):
        decision = "investigate"
    elif report["wins"]:
        decision = "retain_for_review"
    else:
        decision = "trial_removal"
    return dict(planned=len(tasks), decision=decision, **report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        report = score(json.loads(args.manifest.read_text(encoding="utf-8")),
                       json.loads(args.observations.read_text(encoding="utf-8")))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return int(report["decision"] not in ("retain_for_review", "trial_removal"))


if __name__ == "__main__":
    raise SystemExit(main())
