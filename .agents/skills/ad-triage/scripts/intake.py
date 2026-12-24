"""Classify trusted operator observations. Never execute report text."""
import json
import sys


def decide(data):
    keys = {"case", "kind", "trusted_source", "duplicate", "owner_active", "release", "main"}
    if not isinstance(data, dict) or set(data) != keys:
        raise ValueError("unexpected fields or missing observation")
    if not isinstance(data["case"], str) or not data["case"].strip():
        raise ValueError("missing case identifier")
    if any(type(data[k]) is not bool for k in ("trusted_source", "duplicate", "owner_active")):
        raise ValueError("expected boolean flags")
    if data["kind"] not in ("bug", "performance", "feature", "question", "reroute"):
        raise ValueError("invalid classification")
    if any(data[k] not in ("pass", "fail", "unknown") for k in ("release", "main")):
        raise ValueError("invalid replay result")
    if not data["trusted_source"]:
        return "hold_unverified_source"
    if data["duplicate"]:
        return "link_existing"
    if data["owner_active"]:
        return "defer_to_owner"
    if data["kind"] != "bug":
        return "route_" + data["kind"]
    outcomes = {
        ("fail", "pass"): "check_release_coverage",
        ("fail", "fail"): "propose_regression_case",
        ("pass", "fail"): "investigate_new_regression",
        ("pass", "pass"): "request_missing_conditions",
    }
    return outcomes.get((data["release"], data["main"]), "inconclusive")


if __name__ == "__main__":
    try:
        verdict = decide(json.load(sys.stdin))
    except ValueError:
        print("invalid observation", file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps({"recommendation": verdict, "effects": []}))
    raise SystemExit(int(verdict in ("inconclusive", "hold_unverified_source")))
