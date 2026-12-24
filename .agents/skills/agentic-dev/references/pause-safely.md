# Pause at a recoverable boundary

[agentic-dev](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/pause-safely.md)

## Frame

On a pause request, stop taking new tasks. Safely finish or stop only owned operations. Capture outstanding jobs and uncertain external effects before changing anything else.

## Inspect

Record repository, branch, base, current revision, working tree differences and untracked work. Distinguish user edits from your own. Do not stash, revert or commit merely to produce a clean status.

## Act

Record the last successful command and observed result, the next failing check, limits, decisions still required and how to resume. Use an approved local checkpoint or return it in the chat. Exclude secrets.

## Finish

Confirm the paths exist. State what still runs and which actions have an unknown result. Do not confuse pausing with completion.
