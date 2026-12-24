# Optimize against a budget

[ad-eval](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/hillclimb.md)

## Frame

Set the objective, units, target, maximum trials, elapsed budget, correctness constraints and permitted worst-case regressions. Verify the harness detects a known slowdown or deliberately missing work on scratch data.

## Inspect

Freeze the harness, workload and starting revision. Estimate baseline variation. For each trial predict which resource will change, then change one mechanism in isolation. Compare the trial to the last retained candidate.

## Act

Keep only a repeatable improvement beyond noise with all correctness gates intact. Discard only the trial’s own changes. Record hypothesis, base, samples, decision and evidence even for failures. Revisit a shared assumption after consecutive misses.

## Keep a reproducible sequence of trials

First vary a realistic dimension, such as record count or contention. If the harness cannot distinguish a small run from a saturated one, fix it before freezing the baseline. Log trial ID, parent, predicted mechanism, single change, sample paths, correctness, delta, retained revision and reason. Compare each attempt with its actual parent. Never accumulate unmeasured edits.

After a rejection, remove only the experiment in its isolated copy. Confirm the parent produces the original output before starting again. After repeated ties inspect the remaining cost profile and change categories. Treat a combination of two near misses as a fresh trial against the retained parent. Stop at the declared limit even with ideas left. Compare the final chain against the initial baseline and list the next untested mechanism.

## Finish

Stop on target, exhausted budget, inability to measure or diminishing returns. Retest the winner on the original and a second representative workload. Report both the best observed run and the final repeatable result.
