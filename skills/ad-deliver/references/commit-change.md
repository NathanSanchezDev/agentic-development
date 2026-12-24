# Prepare a focused commit

First distinguish a request for a proposed message from a request to create a commit. Keep unrelated staged work intact.

1. Compare `git status --short`, `git diff` and `git diff --cached`. Inspect relevant new files explicitly. Mark generated outputs, credentials, local overrides and already staged changes outside scope.
2. Describe one observable change and its regression check. Separate mechanical cleanup if it can be reviewed independently. For mixed ownership in the index, stop at a proposed patch until the intended boundary is clear.
3. For an authorized commit, stage only owned files or hunks. Check `git diff --cached --check` and read the entire staged diff again. Ensure tests cover the snapshot being committed. A passing dirty checkout may rely on unstaged files.
4. Commit through the project’s normal hooks. Verify the resulting file list and remaining worktree. A commit alone implies no publication.

**Example subject.** Preserve warehouse identity when rejecting shipment retries. In the body cite the interleaved and cross-warehouse controls and the remaining restart limitation.

[Parent skill](../SKILL.md) · Adapted conceptually from [commit in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/commit.md).
