"""Reconcile assigned pairs with outcome and instruction exposure receipts."""
import json
import sys
from pairs import summarize


def audit(data):
    if not isinstance(data, dict) or set(data) != {"plan", "runs"}:
        raise ValueError("expected plan and runs")
    plan, runs = data["plan"], data["runs"]
    if not isinstance(plan, list) or not plan or not isinstance(runs, list):
        raise ValueError("need a nonempty plan and run list")
    assigned = {}
    for task in plan:
        if (not isinstance(task, dict) or set(task) != {"case", "critical"}
                or not isinstance(task["case"], str) or not task["case"].strip()
                or task["case"] in assigned or type(task["critical"]) is not bool):
            raise ValueError("invalid or repeated assignment")
        assigned[task["case"]] = task["critical"]
    observed = {}
    for row in runs:
        if (not isinstance(row, dict) or set(row) != {"case", "base", "candidate", "loaded", "leak"}
                or not isinstance(row["case"], str) or row["case"] not in assigned
                or row["case"] in observed):
            raise ValueError("invalid, repeated or unplanned run")
        if any(row[k] is not None and type(row[k]) is not bool for k in ("leak", "loaded")):
            raise ValueError("receipt flags must be boolean or null")
        if any(row[k] not in ("pass", "fail", "unknown") for k in ("base", "candidate")):
            raise ValueError("invalid trial outcome")
        observed[row["case"]] = row
    all_pairs, clean, gaps = [], [], {}
    for case, critical in assigned.items():
        row = observed.get(case, {})
        pair = dict(case=case, critical=critical, base=row.get("base", "unknown"),
                    candidate=row.get("candidate", "unknown"))
        all_pairs.append(pair)
        reasons = []
        if not row:
            reasons.append("missing_run")
        else:
            if row["leak"] is not False:
                reasons.append("contaminated" if row["leak"] else "exposure_unknown")
            if row["loaded"] is not True:
                reasons.append("not_loaded" if row["loaded"] is False else "activation_unknown")
            if "unknown" in (pair["base"], pair["candidate"]):
                reasons.append("ungraded")
        if reasons:
            gaps[case] = reasons
        else:
            clean.append(pair)
    totals = summarize(all_pairs, 1)
    decision = totals.pop("verdict")
    if gaps and decision != "reject":
        decision = "incomplete"
    subset = summarize(clean, 1) if clean else None
    if subset:
        del subset["verdict"]
    return dict(assigned=totals, clean=subset, gaps=gaps, decision=decision)


if __name__ == "__main__":
    try:
        report = audit(json.load(sys.stdin))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(report))
    raise SystemExit(int(report["decision"] != "eligible_for_review"))
