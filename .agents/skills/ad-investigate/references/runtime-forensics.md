# Diagnose a running system

[ad-investigate](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/runtime-forensics.md)

## Frame

Identify the authorized environment, revision, process, workload, privacy constraints and maximum sampling overhead. Avoid changing production profiling settings. If no suitable process is available, describe the missing signal.

## Inspect

Choose the signal that matches the symptom. For Go, compare CPU profiles for computation, heap retention after comparable collections for growth, and goroutine stacks for blocked operations. Use existing capture paths on an isolated instance.

## Act

Bracket the same action with a quiet control. Compare normalized samples and inspect the caller beneath a hot library frame. Test a prediction, such as a queue growing only when the consumer falls behind.

## Finish

Report the capture window, trigger, units, first implicated symbol, alternative ruled out and remaining uncertainty. Restore only instrumentation you added. A diagnosis request ends before a patch.
