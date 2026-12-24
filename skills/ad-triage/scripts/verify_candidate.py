"""Check trusted case coordinates and paired existing-fix replays offline."""
import json
import sys


def decide(data):
    fields = {"source", "verdict_source", "active_owner", "baseline", "candidate"}
    if not isinstance(data, dict) or set(data) != fields or type(data["active_owner"]) is not bool:
        raise ValueError("expected source, verdict_source, active_owner and both builds")
    for key in ("source", "verdict_source"):
        src = data[key]
        if (not isinstance(src, dict) or set(src) != {"project", "channel", "root", "case"}
                or any(not isinstance(v, str) or not v.strip() for v in src.values())):
            raise ValueError("invalid source coordinates")
    if data["source"] != data["verdict_source"]:
        return "hold_source_mismatch"
    if data["active_owner"]:
        return "defer_to_owner"
    before, after = data["baseline"], data["candidate"]
    for build in (before, after):
        if (not isinstance(build, dict) or set(build) != {"revision", "fixture", "surface", "runs"}
                or any(not isinstance(build[k], str) or not build[k].strip()
                       for k in ("revision", "fixture", "surface"))
                or not isinstance(build["runs"], list)):
            raise ValueError("invalid build")
        for run in build["runs"]:
            if (not isinstance(run, dict) or set(run) != {"reset", "symptom", "expected"}
                    or any(type(flag) is not bool for flag in run.values())):
                raise ValueError("invalid replay")
    if before["revision"] == after["revision"] or any(
            before[k] != after[k] for k in ("fixture", "surface")):
        return "incomparable"
    if any(len(b["runs"]) < 2 or not all(r["reset"] for r in b["runs"])
           for b in (before, after)):
        return "repeat_from_reset"
    if not all(r["symptom"] and not r["expected"] for r in before["runs"]):
        return "baseline_unstable"
    if any(r["symptom"] for r in after["runs"]):
        return "symptom_present"
    if not all(r["expected"] for r in after["runs"]):
        return "missing_positive_evidence"
    return "candidate_supported"


if __name__ == "__main__":
    try:
        result = decide(json.load(sys.stdin))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(dict(recommendation=result, effects=[])))
    raise SystemExit(int(result != "candidate_supported"))
