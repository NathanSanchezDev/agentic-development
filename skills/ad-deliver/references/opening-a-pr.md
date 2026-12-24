# Prepare a pull request

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/opening-a-pr.md)

## Frame

Verify the repository, intended base, current branch and author-owned paths. Inspect the three-dot diff, untracked artifacts and staged content. Exclude generated credentials, local traces and unrelated user work.

## Inspect

Run the relevant checks and summarize observed behavior. Draft a title naming the changed behavior, then explain why, scope, compatibility, evidence, limitations and recovery. Link sanitized proof.

## Act

If authorized to open a PR, check for an existing PR for the same head and base. Push only the intended branch with an ordinary fast-forward update. Select draft status from the request and project policy. Reconcile ambiguous responses before retrying.

## Prepare the reviewer’s first minute

Use the project title convention and name the affected behavior. Write why the old result mattered, what changed, scope, the rejected alternative a reviewer is likely to ask about, affected callers and verification. Include before and after observations with the tested revision. Keep long logs in a sanitized artifact. Link parent and child changes, marking anything that only works at the combined tip.

Inspect the final diff again after formatting and generated output. Resolve source repository, branch, target repository and actual base. If creation times out, query by all four and verify the head before reusing a result. A matching branch name from another fork proves nothing. Report the resulting state. Monitoring requires its own request.

## Finish

Read back the PR URL, base and head. When access is missing, return the ready-to-use body and specific remaining step. Opening a PR never implies merging it.
