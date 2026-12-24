# Engineering playbooks

Pick a procedure at the point where you need a decision. Each file travels with its parent skill. The first 22 adapt Lauren Tan’s pstack. Seven more draw on workflows in Philipp Schmid’s ia-agents. [Source map](../attributions/README.md)

## Walk through a change

For the shipment bug, [investigate](../skills/ad-investigate/references/investigation.md) before [repairing](../skills/ad-build/references/repair-loop.md). Then [review the change](../skills/ad-verify/references/review-diff.md) against an adjacent retry and a cross-warehouse control. [Prepare the evidence](../skills/ad-deliver/references/pr-evidence.md) only for the revision that passed.

## Verification and delivery

| Procedure | Parent skill |
| --- | --- |
| [Investigate a behavior](../skills/ad-investigate/references/investigation.md) | [ad-investigate](../skills/ad-investigate/SKILL.md) |
| [Diagnose a running system](../skills/ad-investigate/references/runtime-forensics.md) | [ad-investigate](../skills/ad-investigate/SKILL.md) |
| [Read an existing trace](../skills/ad-investigate/references/trace-forensics.md) | [ad-investigate](../skills/ad-investigate/SKILL.md) |
| [Fix a reproduced defect](../skills/ad-build/references/bug-fix.md) | [ad-build](../skills/ad-build/SKILL.md) |
| [Build a vertical slice](../skills/ad-build/references/feature.md) | [ad-build](../skills/ad-build/SKILL.md) |
| [Plan a migration](../skills/ad-build/references/multi-phase-plan.md) | [ad-build](../skills/ad-build/SKILL.md) |
| [Preserve a contract](../skills/ad-build/references/refactoring.md) | [ad-build](../skills/ad-build/SKILL.md) |
| [Prototype a decision](../skills/ad-build/references/prototype.md) | [ad-build](../skills/ad-build/SKILL.md) |
| [Check visual equivalence](../skills/ad-verify/references/visual-parity.md) | [ad-verify](../skills/ad-verify/SKILL.md) |
| [Author a repository skill](../skills/ad-improve/references/authoring-a-skill.md) | [ad-improve](../skills/ad-improve/SKILL.md) |
| [Evaluate an agent procedure](../skills/ad-eval/references/eval.md) | [ad-eval](../skills/ad-eval/SKILL.md) |
| [Diagnose a performance regression](../skills/ad-eval/references/perf-issue.md) | [ad-eval](../skills/ad-eval/SKILL.md) |
| [Optimize against a budget](../skills/ad-eval/references/hillclimb.md) | [ad-eval](../skills/ad-eval/SKILL.md) |
| [Work to a bounded outcome](../skills/agentic-dev/references/autonomous-run.md) | [agentic-dev](../skills/agentic-dev/SKILL.md) |
| [Pause at a recoverable boundary](../skills/agentic-dev/references/pause-safely.md) | [agentic-dev](../skills/agentic-dev/SKILL.md) |
| [Resume a checkpoint](../skills/agentic-dev/references/session-pickup.md) | [agentic-dev](../skills/agentic-dev/SKILL.md) |
| [Prepare a pull request](../skills/ad-deliver/references/opening-a-pr.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Monitor a pull request](../skills/ad-deliver/references/babysit.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Coordinate independent pull requests](../skills/ad-deliver/references/autopilot-full.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Verify a dependent stack](../skills/ad-deliver/references/autopilot-stack.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Ship only the verified revision](../skills/ad-deliver/references/shipping.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Audit worktrees safely](../skills/ad-deliver/references/worktree-cleanup.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |

## Additional development workflows

| Procedure | Parent skill |
| --- | --- |
| [Plan branch cleanup](../skills/ad-deliver/references/cleanup-plan.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Simplify a changed path](../skills/ad-build/references/simplify.md) | [ad-build](../skills/ad-build/SKILL.md) |
| [Prepare a focused commit](../skills/ad-deliver/references/commit-change.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Build a review packet](../skills/ad-deliver/references/pr-evidence.md) | [ad-deliver](../skills/ad-deliver/SKILL.md) |
| [Review a change against behavior](../skills/ad-verify/references/review-diff.md) | [ad-verify](../skills/ad-verify/SKILL.md) |
| [Preserve a lesson from a run](../skills/ad-improve/references/session-lesson.md) | [ad-improve](../skills/ad-improve/SKILL.md) |
| [Repair a failing suite](../skills/ad-build/references/repair-loop.md) | [ad-build](../skills/ad-build/SKILL.md) |
