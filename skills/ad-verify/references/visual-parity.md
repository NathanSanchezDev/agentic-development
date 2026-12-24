# Check visual equivalence

[ad-verify](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/visual-parity.md)

## Frame

Pin the baseline revision or supplied image, viewport, scale, fonts, locale, fixtures, animation state and theme. Identify important states, such as empty, loading, populated, error and keyboard focus.

## Inspect

Render the reference twice under identical conditions. If it drifts, isolate the source of noise first. Preserve the reference. If a separate task permits a tolerance, report that measurement separately from exact parity.

## Act

Run the existing screenshot test or pixel comparator against the candidate. Record changed pixels, image dimensions and diff artifacts per state. Inspect significant differences for clipping or missing content. For exact parity require zero differences.

## Distinguish a changed component from a noisy capture

Freeze the reference images, capture code and comparator separately from the implementation. Record font versions, device scale, viewport, theme, locale, focus, motion and loaded data. Capture the unmodified component twice. Differences on that control make the run inconclusive. Stabilize the environment separately before comparing the candidate.

Use a matrix of default, hover, focus, disabled, error and relevant responsive states. Compare dimensions first, then changed pixel count and bounding rectangle per state. Exact parity requires zero changed pixels. Keep before, after and difference images. Never widen a mask, crop an offending region or regenerate the target during migration. Fix one component and rerun the full matrix plus keyboard interaction. Treat intentional redesign as a separate decision.

## Finish

Report states checked and blocked. If only visual inspection was available, label it qualitative. Never infer pixel equality from a passing build or replace the reference to conceal a difference.
