# Separate specification review from code quality review

Use when a patch is easy to read but might solve the wrong problem, or when a team is considering adding more agents to every change.

## What changed for Jesse Vincent

In [Superpowers 4](https://blog.fsck.com/2025/12/18/superpowers-4/), Vincent describes splitting review into two passes and repeating review after corrections. By [Superpowers 6.4](https://blog.fsck.com/2026/09/21/superpowers-6.4/), he reported revisiting inline execution as model behavior changed. The [inline procedure](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md) and [delegated procedure](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md) preserve different trade-offs. His results motivate a local comparison. They cannot predict your own latency or cost.

## Two questions at one revision

**Pass one. Did we build the right thing?** Compare the user’s acceptance cases to a running candidate. Check omitted behavior, extra features, unexpected writes and compatibility. A missing requirement goes back to implementation before polish.

**Pass two. Is the implementation sound?** Examine failure handling, resource growth, naming, data ownership and the strength of tests. Record findings with a trigger and consequence. After a fix, recheck the affected claims against the new revision.

A single engineer can do the passes in sequence. Label that self-review. For an independent assessment give a different reviewer the original contract, immutable revision and evidence. Keep the implementer’s verdict out of the initial review.

## Exercise

The scoped consumer passes every current fixture. For the requirement “avoid repeated debits in this finite replay,” it satisfies the stated examples. For a long-running worker, the set of IDs can grow without bound and disappear on restart. Identify which issue violates the stated requirement and which needs a new service-level decision.

**Keep or revert.** Try the same tasks inline and with independent review when available. Compare missed requirements, incorrect approvals, review delay and total spend including corrections. Retain mandatory human approvals in both variants. Drop duplicated review work that finds no new class of failure.

[Review a diff](../skills/ad-verify/references/review-diff.md) · [Evaluate a procedure](../skills/ad-eval/references/eval.md)
