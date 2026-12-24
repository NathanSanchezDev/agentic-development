# Monitor a pull request

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/babysit.md)

## Frame

Identify the requested mode and deadline. For a status request, take one snapshot. For review work, focus on unresolved threads. For monitoring, use an available authorized mechanism with a bounded interval.

## Inspect

Read the latest head, base, required checks, branch rules, review state and outstanding threads. Distinguish a failed job from missing checks or a queued runner. Invalidate stale results after a push.

## Act

Inspect logs for the first actionable cause. Retry a transient failure only within scope. Draft a response for a thread and verify the fix before marking it resolved. Publish comments only when requested.

## Finish

Stop at readiness, a real block, deadline or user cancellation. Report the last checked revision and outstanding owners. Never imply monitoring continues after the session ends without an active mechanism.
