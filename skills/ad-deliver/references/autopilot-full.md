# Coordinate independent pull requests

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autopilot-full.md)

## Frame

Freeze the authorized queue, base, ownership, allowed operations, review requirements and deadline. Separate independent PRs from dependent stacks. A request to assess the queue leaves every head untouched.

## Inspect

Give each change its own working state. Record revision, diff scope, required CI, review verdict and reproducer. When independent verification is required, never substitute the author’s report. Park blocked items and continue unrelated work.

## Act

Refresh every head and relevant base before deciding readiness. Changed code invalidates prior evidence. Use the local queue checker as a planning aid. Require the live forge to enforce current policy.

## Keep ownership distinct from verification

Maintain one record per independent item with target, permitted effects, owner, base, head, last durable artifact, verifier, verdict and next check. Keep each branch based on the agreed integration branch. Move an actual dependency into [stack mode](autopilot-stack.md). A single operator can prepare and test changes serially. Leave independent review pending if nobody else can supply it.

At code readiness, have a non-author compare base and candidate on the real path. Distinguish inherited failures from introduced ones. Recheck a small correction and its affected neighbors. Repeat the whole review for changed behavior, weakened tests or a redesign. Never accept a disabled check as a fix.

On each scheduled review inspect artifacts for progress. Distinguish an owner waiting on a decision from one who lost its workspace. Revoke or confirm release of the original write lease before handing off. A stop freezes every writer. Preserve receipts and surface unknown operations. Route an authorized item to [shipping](shipping.md) only after fresh verification.

## Finish

If merge permission explicitly covers this item, follow the shipping procedure for it. Otherwise finish with a readiness table, failed checks, ownership and next actions. Never let a queue item authorize a different PR.
