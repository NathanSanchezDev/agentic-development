"""Classify a root-first, unmerged stack snapshot. Never contact a forge."""
import json
import sys


def assess(data):
    if not isinstance(data, dict) or set(data) != {"root", "mode", "items"}:
        raise ValueError("expected root, mode and items")
    mode, rows, parent = data["mode"], data["items"], data["root"]
    if mode not in ("snapshot", "threads", "drive") or not isinstance(rows, list) or not rows:
        raise ValueError("invalid mode or empty stack")
    if not isinstance(parent, str) or not parent.strip():
        raise ValueError("invalid root")
    seen, numbers, issues = {parent}, set(), []
    for row in rows:
        fields = {"pr", "head", "base", "conflict", "open_threads", "ci", "ci_head",
                  "verdict", "review_head", "review_base", "independent", "policy"}
        if not isinstance(row, dict) or set(row) != fields:
            raise ValueError("missing or unexpected item fields")
        pr, head = row["pr"], row["head"]
        if type(pr) is not int or pr < 1 or pr in numbers:
            raise ValueError("invalid or duplicate PR")
        numbers.add(pr)
        if any(not isinstance(row[k], str) or not row[k].strip()
               for k in ("head", "base", "ci_head", "review_head", "review_base")):
            raise ValueError("invalid revision")
        if head in seen or head == row["base"]:
            raise ValueError("repeated or cyclic head")
        seen.add(head)
        if (type(row["open_threads"]) is not int or row["open_threads"] < 0
                or type(row["conflict"]) is not bool or type(row["independent"]) is not bool
                or row["ci"] not in ("missing", "waiting", "pass", "fail")
                or row["policy"] not in ("clear", "blocked", "unknown", "queued")
                or row["verdict"] not in ("pass", "fail", "missing")):
            raise ValueError("invalid observation")
        current_ci = row["ci_head"] == head
        current_review = (row["review_base"], row["review_head"]) == (parent, head)
        checks = [
            ("base_moved", row["base"] != parent),
            ("conflict", row["conflict"]),
            ("threads", row["open_threads"] > 0),
            ("failed_ci", current_ci and row["ci"] == "fail"),
            ("stale_ci", not current_ci),
            ("pending_ci", row["ci"] in ("missing", "waiting")),
            ("stale_review", not current_review),
            ("needs_verifier", not row["independent"]),
            ("review_" + row["verdict"], row["verdict"] != "pass"),
            ("policy_" + row["policy"], row["policy"] != "clear"),
        ]
        for priority, (reason, present) in enumerate(checks):
            if present and (mode != "threads" or reason == "threads"):
                issues.append((priority, pr, reason))
        parent = head
    # Stable ordering preserves root-first order within each tier.
    issues.sort(key=lambda item: item[0])
    findings = [dict(pr=pr, reason=reason) for _, pr, reason in issues]
    status = "attention" if findings else ("threads_clear" if mode == "threads" else "ready_for_handoff")
    return dict(status=status, first=next(iter(findings), None), findings=findings, effects=[])


if __name__ == "__main__":
    try:
        report = assess(json.load(sys.stdin))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(report))
    raise SystemExit(int(bool(report["findings"])))
