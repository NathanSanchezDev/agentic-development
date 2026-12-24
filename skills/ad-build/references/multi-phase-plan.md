# Plan a migration

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md)

## Frame

Identify the target contract, existing clients, in-flight data, compatibility period and rollback horizon. Sketch the dependency graph. Decide which writes can occur independently and which require a single owner.

## Inspect

Give every phase an input revision, artifacts, exit check, owner decision and recovery action. Mark data transformations that cannot be undone by reverting a binary.

## Act

For a schema migration, consider additive schema, compatible writer, bounded backfill, reconciliation, read switch and eventual retirement. Include a mixed-version check and counts before and after backfill.

## Make each phase executable

Assign IDs and draw dependency edges. For each ID supply base, owner, files or interfaces, expected artifact, review decision, commands, observable thresholds, evidence slots and a rollback trigger. Distinguish independent work from work based on an earlier patch. Settle a technical uncertainty with a disposable probe when in scope. Keep unresolved policy choices visible.

For a stored format, use the following sequence.

- P1 accepts old and new rows. Verify both fixtures and one malformed row on a disposable store.
- P2 depends on P1. Switch producers, interrupt a backfill and measure lock time. Keep old reads during rollback.
- P3 waits for old writer retirement and rollback-window expiry. Remove compatibility only after observing zero old writes over the agreed window.

For each phase mark unit, live path and performance checks pending, verified with evidence, or inapplicable with reason. Deliver the plan with review gates and stop.

## Finish

Return an ordered checklist, unresolved decisions and a first safe phase. A planning request stops here without creating branches or editing product code.
