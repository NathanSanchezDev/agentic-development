---
name: ad-deliver
description: "Prepare a PR, audit CI or review threads, assess a queue or stack, execute specifically authorized delivery, or audit worktrees for cleanup."
---

# Deliver

A status check, a draft, publication, merge and deployment are distinct requests. Inspect live branch protection, not just local summaries. Use [the queue checker](scripts/queue_check.py) with [the queue contract](references/queue.md) for an offline readiness calculation. For conflicts, threads and check priority use the [snapshot monitor](references/monitor.md). Both tools are read-only.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Prepare a pull request](references/opening-a-pr.md)
- [Monitor a pull request](references/babysit.md)
- [Coordinate independent pull requests](references/autopilot-full.md)
- [Verify a dependent stack](references/autopilot-stack.md)
- [Ship only the verified revision](references/shipping.md)
- [Audit worktrees safely](references/worktree-cleanup.md)
- [Plan branch cleanup](references/cleanup-plan.md)
- [Prepare a focused commit](references/commit-change.md)
- [Build a review packet](references/pr-evidence.md)



Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
