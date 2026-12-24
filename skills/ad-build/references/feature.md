# Build a vertical slice

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/feature.md)

## Frame

Write one example of success, one failure and one explicit exclusion. Trace how a user or caller enters the feature. Identify persisted data, external effects, backward compatibility and permissions.

## Inspect

Compare two possible state owners. Settle the input and outcome before splitting work. Separate independent files from coordinated schema or generated-code changes. Sequence shared writes.

## Act

Implement the thinnest end-to-end route. Exercise decoding, domain logic, storage and readback as available. For an asynchronous operation, check both acceptance and eventual terminal state. Exercise cancellation and retry.

## Finish

Verify the user path on the integrated candidate. Show the change in behavior, rollout condition, fallback and coverage gaps. Leave deployment or PR creation to an authorized delivery task.
