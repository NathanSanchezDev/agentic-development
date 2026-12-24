# Verify a dependent stack

[ad-deliver](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autopilot-stack.md)

## Frame

Start at the root. Confirm each child’s declared base equals the intended parent, identify independent siblings and list head and base revisions. Reject a cycle or missing parent.

## Inspect

Test each candidate against its actual parent and check the combined tip. Record where a failure first appears. If a parent changes, invalidate downstream evidence and repeat affected checks after any authorized restack.

## Act

Use the queue checker in stack mode with items ordered root first. An unverified parent blocks its descendants even if their checks are green. Report the verified prefix and the first gap.

## Reconcile moved ancestors

Inherit the [owner and verifier roles](autopilot-full.md) with one override. This mode ends at verified handoff, even on a queue that usually merges. Put that stop in every brief, checkpoint and restart. For A → B → C, record the actual base and head for each edge and a separate combined-tip run. A sibling of B starts a separate branch of the graph.

When A changes, mark B and C pending. Compare old and new patch identities where available. An unchanged patch can explain which old notes still apply. New base behavior, conflict resolutions and CI still need fresh checks. Rebuild only authorized edges from the bottom, rerun on each actual parent and verify the tip. Report the first gap per chain. Freeze handed-off heads.

## Finish

Hand off the stack without merging or enabling automatic merge. Do not modify a handed-off branch without further scope.
