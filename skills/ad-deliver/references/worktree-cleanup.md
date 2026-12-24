# Audit worktrees safely

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md)

## Frame

Inventory worktrees with git worktree list --porcelain. For each candidate check branch, detached commits, upstream, merge status against the intended base, locks, active users and nested repositories.

## Inspect

Check staged, unstaged, untracked and ignored files. A clean tracked diff alone does not show recoverability. Hold any ambiguous, active, locked, unmerged or user-owned tree. Avoid searching unrelated chats.

## Act

Default to a report. Remove a confirmed disposable path only under explicit scope using normal git worktree remove. If Git refuses, stop for that path. Never force deletion, recursively erase directories or delete branches, simulators or user data by association.

## Classify recoverability before estimating savings

Read the worktree inventory with paths preserved. Record filesystem free space, root path, locked or prunable status, branch or detached head, intended integration ref and whether unique commits remain. Inspect each path with git status --porcelain=v1 --untracked-files=all --ignored and check active processes, work owners and submodules. Keep file contents private. A squash merge may require an explicit patch comparison.

Classify each path as active, unique work, uncertain or confirmed disposable. Treat unrecognized ignored files and unavailable owners as uncertain. Re-read path, head, locks and dirty state immediately before a permitted removal. If any changed, hold the path. Re-measure the same filesystem afterward. Account for shared objects and avoid projecting directory sizes as reclaimed space.

## Finish

Re-list the worktrees and verify preserved paths. Report retained reasons, exact removed paths and measured disk changes only if measured.
