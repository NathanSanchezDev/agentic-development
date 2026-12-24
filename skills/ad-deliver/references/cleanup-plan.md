# Plan branch cleanup

A deleted remote branch tells you its old name disappeared. It leaves open who owns the local commits and whether a pull request was squash-merged.

1. Inspect `git branch -vv`, `git worktree list --porcelain` and the intended integration branch. Treat stale remote tracking information as uncertain. A missing upstream is a lead.
2. Run the [worktree audit](worktree-cleanup.md). Check each tip against the intended base with `git merge-base --is-ancestor <tip> <base>`. Exit 1 leaves ancestry unproven. Investigate squash or rebase evidence separately.
3. Classify each path as active, contains private work, needs owner review or confirmed disposable. Record branch, tip, base, evidence and outstanding work. Report by default.
4. If cleanup was requested for an identified target, recheck its tip and local state immediately before acting. Use only normal removal within that scope. Retain anything Git refuses. Re-list the remaining paths.

**Example.** A branch marked gone contains a local fix that never reached the base. Retain it even if its tracked files are clean.

[Parent skill](../SKILL.md) · Adapted conceptually from [clean-git in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/clean-git.md).
