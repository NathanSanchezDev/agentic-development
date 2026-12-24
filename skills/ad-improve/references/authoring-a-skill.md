# Author a repository skill

[ad-improve](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md)

## Frame

Start with a repeated high-cost failure and an example request that should stay outside the skill. Inspect nearby skills for overlap. Prefer a small edit if it changes the right decision.

## Inspect

Create a lower-case folder in the project’s skill directory with SKILL.md frontmatter containing name and description. Name the trigger, evidence, limits and stop condition. Put executable checks under scripts and optional procedures under references. Resolve links from the skill file.

## Act

Check discovery in a fresh session in each supported runner at the repo root. Run the positive case, negative case and a blocked case. A structural validator checks packaging only. Keep unrun behavior tests clearly labeled.

## Verify discovery separately from execution

Write a positive request in ordinary user language and a close request that should stay read-only. Check the name and description alone against both. Then load the procedure and follow every referenced path from its own directory in a clean copy. Exercise the smallest end-to-end example from an unrelated working directory. Remove one prerequisite and verify a useful stop before effects.

Keep only decisions in the entry file. Move large examples and drivers into relative references. Record input, expected transition, actual transition and evidence of activation separately. For prose quality, compare anonymous outputs with the same brief. If a new rule fixes one case and broadens activation on the neighbor, narrow the trigger before release.

## Finish

Return the changed path, example invocation, expected observations and known dependencies. Install to a different repository or user directory only on request.
