# Fix a reproduced defect

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/bug-fix.md)

## Frame

Pin the failing version, small input and expected state from the contract. Reproduce the user-visible symptom. If the baseline cannot run, distinguish missing setup from failure to reproduce and avoid inventing evidence.

## Inspect

List two plausible mechanisms and design a separating case. For A, B, A, compare A, A to distinguish a last-key cache from a missing check. Pin the failing assertion before editing the behavior.

## Act

Correct the earliest invalid decision. Search sibling handlers for the same defect without sweeping unrelated changes into the patch. Do not rewrite the fixture or suppress legitimate retries to make the example pass.

## Finish

Rerun the original surface, the separating case, a valid control and the surrounding suite. Return the before and after values, changed boundary and remaining restart or concurrency risk.
