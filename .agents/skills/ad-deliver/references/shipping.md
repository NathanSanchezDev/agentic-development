# Ship only the verified revision

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/shipping.md)

## Frame

Resolve the explicit targets and authority. Distinguish merging a PR from deploying a release. Require independently reviewed current evidence where policy demands it. Record the head, base and recovery procedure.

## Inspect

Walk the dependency order. Stop at the first unreviewed, changed, conflicted or failing item. Refresh required checks and permissions just before acting. Use an expected-head condition where supported. If concurrency cannot be controlled, return a manual gate.

## Act

Perform only the authorized operation. Read back the actual merge commit or release status. On timeout, query the destination before any retry. Re-evaluate the next item against its new base. Never bypass protections or force a stale head.

## Finish

Report what landed with links, what remains and how to recover. A merge receipt proves nothing about production readiness. Deployment needs its own observable health check.
