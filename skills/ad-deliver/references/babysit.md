# Monitor a pull request

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/babysit.md)

## Frame

Identify the requested mode and deadline. For a status request, take one snapshot. For review work, focus on unresolved threads. For monitoring, use an available authorized mechanism with a bounded interval.

## Inspect

Read the latest head, base, required checks, branch rules, review state and outstanding threads. Distinguish a failed job from missing checks or a queued runner. Invalidate stale results after a push.

## Act

Inspect logs for the first actionable cause. Retry a transient failure only within scope. Draft a response for a thread and verify the fix before marking it resolved. Publish comments only when requested.

## Choose the next observation

Declare snapshot, threads only or drive to readiness. Snapshot reads once. Threads only examines the specified discussion without repairing CI. For a drive, scan the whole requested stack for conflicts before unresolved threads, then failed checks, waiting checks and policy gates. Within a tier start at the root. Stop at a conflict and name the branch and new callers to inspect during a separate rebase. See the [offline monitor](monitor.md).

For each human or bot claim, read its original revision and the latest code. Reproduce the stated case. Classify as confirmed, already fixed, contradicted by an invariant, or uncertain. Cite the exact test or revision for a dismissal. Escalate unresolved high-impact data, billing or access concerns. When edits and responses are authorized, verify and publish the fix before replying with the revision. Recheck the thread after any race.

One fresh run can distinguish a suspected flake. Compare failures on the base. A missing required run stays pending. After any head change refresh all evidence. Leave approval to its owner.

## Finish

Stop at readiness, a real block, deadline or user cancellation. Report the last checked revision and outstanding owners. Never imply monitoring continues after the session ends without an active mechanism.
