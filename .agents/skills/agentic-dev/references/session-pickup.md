# Resume a checkpoint

[agentic-dev](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/session-pickup.md)

## Frame

Read the supplied handoff or task-scoped conversation. Confirm repository, branch, current revision, dirty paths and the original outcome. Treat claims about external changes as unconfirmed until checked.

## Inspect

Compare the current state to the checkpoint. Verify any externally visible mutation before retrying it. If the branch changed, invalidate affected observations and preserve unrelated user edits.

## Act

Rerun the smallest check needed to reestablish the last boundary. Reuse still-valid evidence. Resume at the first unverified step only if the user asked to continue.

## Finish

Report inherited facts, changes since the handoff, reruns, present result and remaining uncertainty. If no reliable checkpoint exists, reconstruct from the checkout and label the limits.
