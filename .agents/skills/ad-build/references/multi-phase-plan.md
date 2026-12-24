# Plan a migration

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md)

## Frame

Identify the target contract, existing clients, in-flight data, compatibility period and rollback horizon. Sketch the dependency graph. Decide which writes can occur independently and which require a single owner.

## Inspect

Give every phase an input revision, artifacts, exit check, owner decision and recovery action. Mark data transformations that cannot be undone by reverting a binary.

## Act

For a schema migration, consider additive schema, compatible writer, bounded backfill, reconciliation, read switch and eventual retirement. Include a mixed-version check and counts before and after backfill.

## Finish

Return an ordered checklist, unresolved decisions and a first safe phase. A planning request stops here without creating branches or editing product code.
