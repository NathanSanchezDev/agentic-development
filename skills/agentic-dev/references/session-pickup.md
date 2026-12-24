# Resume a checkpoint

[agentic-dev](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/session-pickup.md)

## Frame

Read the supplied handoff or task-scoped conversation. Confirm repository, branch, current revision, dirty paths and the original outcome. Treat claims about external changes as unconfirmed until checked.

## Inspect

Compare the current state to the checkpoint. Verify any externally visible mutation before retrying it. If the branch changed, invalidate affected observations and preserve unrelated user edits.

## Act

Rerun the smallest check needed to reestablish the last boundary. Reuse still-valid evidence. Resume at the first unverified step only if the user asked to continue.

## Reconstruct a small ledger

Match each planned unit to its current artifact, revision, last observation and outstanding decision. Classify as still valid, superseded, pending or unobservable. A matching commit can retain a unit result while a changed service image invalidates a runtime check. Check destination state for every uncertain write before entering the next unit.

Choose one outcome. Return a brief for recall, hand back a completed recommendation, revisit a contradicted decision with the new evidence, or route the first pending step to the right procedure. For continuation, validate the original success condition on the actual artifact. Avoid replaying earlier destructive setup. Record which evidence was reused and which check changed the verdict.

## Finish

Report inherited facts, changes since the handoff, reruns, present result and remaining uncertainty. If no reliable checkpoint exists, reconstruct from the checkout and label the limits.
