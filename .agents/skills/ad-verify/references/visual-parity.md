# Check visual equivalence

[ad-verify](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/visual-parity.md)

## Frame

Pin the baseline revision or supplied image, viewport, scale, fonts, locale, fixtures, animation state and theme. Identify important states, such as empty, loading, populated, error and keyboard focus.

## Inspect

Render the reference twice under identical conditions. If it drifts, isolate the source of noise first. Preserve the reference. Predeclare any permitted tolerance or masking and justify it.

## Act

Run the existing screenshot test or pixel comparator against the candidate. Record changed pixels, image dimensions and diff artifacts per state. Inspect significant differences for clipping or missing content. For exact parity require zero differences.

## Finish

Report states checked and blocked. If only visual inspection was available, label it qualitative. Never infer pixel equality from a passing build or replace the reference to conceal a difference.
