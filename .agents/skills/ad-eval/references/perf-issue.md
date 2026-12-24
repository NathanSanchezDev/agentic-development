# Diagnose a performance regression

[ad-eval](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/perf-issue.md)

## Frame

Choose the end-to-end metric, unit, workload, correctness check and decision threshold. Record hardware limits, build flags, input cardinality, concurrency, runtime version and cache state.

## Inspect

Warm both versions equally. Alternate base and candidate runs. Collect raw duration, work completed and errors. Capture diagnostic profiles separately. In Go, use a narrow benchmark with allocation counts and a service-level workload to confirm its relevance.

## Act

Trace the limiting operation. Change one cause and repeat the same sequence. Check output equality and whether time moved to another phase. A lower median with dropped messages is a regression.

## Finish

Report run count, spread, effect size, bottleneck evidence, artifacts and the validity of the comparison. If noise dominates, label it inconclusive. Hand repeated optimization to the hillclimb procedure.
