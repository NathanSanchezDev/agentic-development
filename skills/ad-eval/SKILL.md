---
name: ad-eval
description: "Measure performance, run a bounded optimization, compare designs or evaluate two agent procedures using matched cases and independent checks."
---

# Evaluate

For an agent comparison read the eval playbook. For one regression choose perf-issue. For a target and a trial budget choose hillclimb. Use the [paired-results checker](scripts/pairs.py) on recorded outcomes with the [input contract](references/pairs.md). For missing assignments and exposure receipts use the [trial audit](references/trial-audit.md). Neither checker calls a model.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Evaluate an agent procedure](references/eval.md)
- [Diagnose a performance regression](references/perf-issue.md)
- [Optimize against a budget](references/hillclimb.md)

## arena

**Compare designs.** Fix the rubric and vetoes before seeing proposals. Compare at least two genuinely different designs on the same workload. With permission for independent trials, separate writers from judges and remove author labels. Otherwise identify the comparison as single-session. Pick a baseline by correctness, failure containment, then cost. Recheck each borrowed improvement independently and record dropouts.

Give each candidate the same artifact contract and three to six observable criteria. Use distinct writable areas and hide authors from a judge where feasible. Grade each criterion against artifacts before reading other scores. Resolve disagreement by re-running the decisive case. If the proposals solve different problems, repair the brief and restart. Prefer the smallest maintainable interface on a tie. Start from one passing design, port only justified improvements and record donor, rejected idea, resulting check and remaining uncertainty.

## benchmark-checklist

**Audit a performance claim.** Inspect what starts and stops the clock. Equalize data size, concurrency, warm-up and resource limits. Count actual results, errors, retries and cache hits. Alternate versions, report raw runs and spread, and take a separate profile to locate the limiting resource. Check the magnitude against available CPU, disk or network capacity and a user-visible metric. Treat missing work or overlapping noise as inconclusive.

Write the threshold and acceptable noise before timing. Check release flags, data residency, inputs, cache state and correctness parity. Aim for at least five alternating samples per side, retaining every result. Report a smaller run as exploratory. Check completed identities and bytes at the receiver against the source. Compare implied throughput with measured capacity. Investigate cached, compressed or skipped work. Profile outside the timed series. Name the bottleneck, explain why doubling is unlikely and repeat on a real user operation.

## Harness comparisons

When changing instructions, tool access or response size, vary one element at a time. Freeze the model, permissions, fixtures and independent checks. Include a task that needs omitted evidence. Charge follow-up reads, failures and retries to the same trial. Compare pass counts, critical failures and total spend per verified success. Report payload bytes separately from measured token usage. Treat a missing bill as unknown and a zero-success ratio as undefined.

This comparison draws on [Philipp Schmid’s AI Engineer talk](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s).

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
