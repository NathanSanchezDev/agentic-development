# Diagnose a performance regression

[ad-eval](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/perf-issue.md)

## Frame

Choose the end-to-end metric, unit, workload, correctness check and decision threshold. Record hardware limits, build flags, input cardinality, concurrency, runtime version and cache state.

## Inspect

Warm both versions equally. Alternate base and candidate runs. Collect raw duration, work completed and errors. Capture diagnostic profiles separately. In Go, use a narrow benchmark with allocation counts and a service-level workload to confirm its relevance.

## Act

Trace the limiting operation. Change one cause and repeat the same sequence. Check output equality and whether time moved to another phase. A lower median with dropped messages is a regression.

## Order experiments by the cost of the mechanism

Capture one slow and one normal user action with input size, completed work, resource counters and a critical path. Pick the first hypothesis supported by the trace. Can the work disappear, run once, shrink, use a cheaper algorithm, leave the critical path or safely overlap? Before caching, test invalidation. Before deferring, measure the next interaction. Before concurrency, measure contention and partial failure.

Run the [measurement checks](../SKILL.md#benchmark-checklist) on both builds. Keep diagnostic profiles separate from timed trials. Report raw samples, median, spread, absolute change, relative change for nonzero baselines and artifact paths. A faster query with unchanged end-to-end time leaves a user latency target unmet. Stop when the target holds or move a sustained search to [hillclimb](hillclimb.md).

## Finish

Report run count, spread, effect size, bottleneck evidence, artifacts and the validity of the comparison. If noise dominates, label it inconclusive. Hand repeated optimization to the hillclimb procedure.
