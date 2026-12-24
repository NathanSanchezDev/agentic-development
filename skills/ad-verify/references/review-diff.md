# Review a change against behavior

Declare the review range. For a working tree include staged and unstaged changes and relevant new files. For a branch use the merge base and exact head. Record omitted paths.

1. Trace each changed input to the first externally visible effect. Check who may call it, how inputs fail, and what a retry or cancellation does.
2. Read the test as an adversary of the implementation. Can a broken version still satisfy it? Run a discriminating control in an isolated checkout where available.
3. Record location, triggering input, expected outcome, observed or predicted effect and the smallest check that resolves uncertainty. Put reproducible correctness or data loss concerns first. Keep style feedback separate.
4. State reviewed scope, checks run and gaps. A review request ends with findings. Editing the patch can invalidate the review snapshot.

**Example finding.** In the last-ID branch of the replay, processing B replaces A. A second A then reduces west to five instead of seven. Require the interleaved case alongside the adjacent case.

[Parent skill](../SKILL.md) · Adapted conceptually from [review-changes in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/review-changes.md).
