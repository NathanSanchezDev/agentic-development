# Fix a reproduced defect

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/bug-fix.md)

## Frame

Pin the failing version, small input and expected state from the contract. Reproduce the user-visible symptom. If the baseline cannot run, distinguish missing setup from failure to reproduce and avoid inventing evidence.

## Inspect

List two plausible mechanisms and design a separating case. For A, B, A, compare A, A to distinguish a last-key cache from a missing check. Pin the failing assertion before editing the behavior.

## Act

Correct the earliest invalid decision. Search sibling handlers for the same defect without sweeping unrelated changes into the patch. Do not rewrite the fixture or suppress legitimate retries to make the example pass.

## Isolate the first bad transition

Write a short ledger with prediction, probe, observation and remaining causes. Bisect the flow at an observable boundary. For a double shipment, count producer sends, consumer invocations and durable writes for the same key. Two writes from one invocation rule out duplicate delivery as the sole cause. Repeat closer to the first divergence. Drop speculative guards that the trace cannot justify.

Use the [test-first procedure](../SKILL.md#tdd). Preserve the failing test separately from the fix in the review diff or ordered commits when requested. Re-run the original driver on the candidate and record build, action, expected and observed values for both versions. If a helper passes while the actual event still fails, reopen the diagnosis. If the driver cannot run, hand off the exact repro with status pending.

## Finish

Rerun the original surface, the separating case, a valid control and the surrounding suite. Return the before and after values, changed boundary and remaining restart or concurrency risk.
