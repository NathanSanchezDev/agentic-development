# Pause at a recoverable boundary

[agentic-dev](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/pause-safely.md)

## Frame

On a pause request, stop taking new tasks. Safely finish or stop only owned operations. Capture outstanding jobs and uncertain external effects before changing anything else.

## Inspect

Record repository, branch, base, current revision, working tree differences and untracked work. Distinguish user edits from your own. Do not stash, revert or commit merely to produce a clean status.

## Act

Record the last successful command and observed result, the next failing check, limits, decisions still required and how to resume. Use an approved local checkpoint or return it in the chat. Exclude secrets.

## Prove the checkpoint survives a cold start

Pass a stop to each owned worker and record acknowledgments, active leases and jobs you could not cancel. Block a replacement writer while another can still publish. If an external operation timed out, save the non-secret request identifier, destination and status lookup. Never resend to make the checkpoint look complete.

Write objective, authority, base and head, changed paths by owner, recoverable patch location if approved, tests run, known failures, open effects, remaining budget and first read-only command. Reopen the checkpoint from a clean working directory. Can a new operator locate the same branch and fixture without conversational context? If edits exist only on a temporary machine, flag loss risk before stopping.

## Finish

Confirm the paths exist. State what still runs and which actions have an unknown result. Do not confuse pausing with completion.
