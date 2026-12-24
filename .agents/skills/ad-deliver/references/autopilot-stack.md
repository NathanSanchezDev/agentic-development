# Verify a dependent stack

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autopilot-stack.md)

## Frame

Start at the root. Confirm each child’s declared base equals the intended parent, identify independent siblings and list head and base revisions. Reject a cycle or missing parent.

## Inspect

Test each candidate against its actual parent and check the combined tip. Record where a failure first appears. If a parent changes, invalidate downstream evidence and repeat affected checks after any authorized restack.

## Act

Use the queue checker in stack mode with items ordered root first. An unverified parent blocks its descendants even if their checks are green. Report the verified prefix and the first gap.

## Finish

Hand off the stack without merging or enabling automatic merge. Do not modify a handed-off branch without further scope.
