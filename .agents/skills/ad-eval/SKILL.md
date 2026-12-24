---
name: ad-eval
description: "Measure performance, run a bounded optimization, compare designs or evaluate two agent procedures using matched cases and independent checks."
---

# Evaluate

For an agent comparison read the eval playbook. For one regression choose perf-issue. For a target and a trial budget choose hillclimb. Use the [paired-results checker](scripts/pairs.py) on recorded outcomes with the [input contract](references/pairs.md). The checker never calls a model.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Evaluate an agent procedure](references/eval.md)
- [Diagnose a performance regression](references/perf-issue.md)
- [Optimize against a budget](references/hillclimb.md)

## arena

**Compare designs.** Fix the rubric and vetoes before seeing proposals. Compare at least two genuinely different designs on the same workload. With permission for independent trials, separate writers from judges and remove author labels. Otherwise identify the comparison as single-session. Pick a baseline by correctness, failure containment, then cost. Recheck each borrowed improvement independently and record dropouts.

## benchmark-checklist

**Audit a performance claim.** Inspect what starts and stops the clock. Equalize data size, concurrency, warm-up and resource limits. Count actual results, errors, retries and cache hits. Alternate versions, report raw runs and spread, and take a separate profile to locate the limiting resource. Check the magnitude against available CPU, disk or network capacity and a user-visible metric. Treat missing work or overlapping noise as inconclusive.

## Harness comparisons

When changing instructions, tool access or response size, vary one element at a time. Freeze the model, permissions, fixtures and independent checks. Include a task that needs omitted evidence. Charge follow-up reads, failures and retries to the same trial. Compare pass counts, critical failures and total spend per verified success. Report payload bytes separately from measured token usage. Treat a missing bill as unknown and a zero-success ratio as undefined.

This comparison draws on [Philipp Schmid’s AI Engineer talk](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s).

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
