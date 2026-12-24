# Monitor a pull request stack offline

Use the [monitor](../scripts/monitor.py) for blocker order across an unmerged chain. Use the [queue checker](queue.md) for separate PRs or a simple consistency check. Both require trusted observations. Neither watches a live repository.

## Find the first blocker

From the project root save the example as stack.json and run `python3 skills/ad-deliver/scripts/monitor.py < stack.json`.

```json
{
  "root": "r0", "mode": "snapshot",
  "items": [
    {"pr": 4, "base": "r0", "head": "r1", "conflict": false, "open_threads": 0,
     "ci": "fail", "ci_head": "r1", "verdict": "pass", "review_base": "r0",
     "review_head": "r1", "independent": true, "policy": "clear"},
    {"pr": 7, "base": "r1", "head": "r2", "conflict": true, "open_threads": 1,
     "ci": "pass", "ci_head": "r2", "verdict": "pass", "review_base": "r1",
     "review_head": "r2", "independent": true, "policy": "clear"}
  ]
}
```

The conflict on PR 7 comes first. Clear only the simulated conflict and the open thread becomes first. With both removed, PR 4’s failing CI becomes first. Rebuild from fresh observations after any actual change. An empty finding list is a handoff. It never authorizes a merge.

## Supply complete observations

- The modes `snapshot` and `drive` use the same single-pass algorithm. A host running drive must supply a fresh snapshot on each wake and enforce cancellation and budget. Mode `threads` restricts the result to discussion and cannot return readiness.
- Use root-first order and actual revision IDs. For a missing check use `missing` and the queried head. For an absent verdict use `missing`, the queried pair and independent false. Never supply imaginary approvals. If conflict status, thread count or revision identity is unknown, collect it first.
- CI is missing, waiting, pass or fail. A verdict is pass, fail or missing. Independent means a non-author exercised the requested behavior. Policy is clear, blocked, unknown or queued. A queued change still requires readback. Remove landed items only after confirming the merge and reconstructing the chain on its new root.
- Exit 0 means clear within the selected mode, 1 means attention, 2 means invalid input. Snapshot freshness, evidence quality and the identity of a reviewer require independent confirmation.

Adapted from [Lauren Tan’s watcher policy](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/scripts/watch-pr/policy.ts). [MIT notice](../../agentic-dev/LICENSE.pstack)
