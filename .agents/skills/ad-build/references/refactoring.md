# Preserve a contract

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/refactoring.md)

## Frame

Capture a representative corpus and pin observable outputs, errors, ordering and side effects. Normalize only nondeterminism you can justify. Record current owners, mutable state and call depth.

## Inspect

Choose a target structure that removes one source of confusion. Identify consumers including external clients, plugins, data readers and generated types. Keep compatibility until dependent consumers migrate.

## Act

Make one structural change at a time. Compare each version on the same corpus. Treat an unexpected difference as a stop signal. Record a newly discovered bug separately from the equivalence claim.

## Finish

Compare the integrated artifact, verify old call sites and report any new indirection or hidden state. Explain the simpler path through one concrete example. Never bless changed output by refreshing snapshots without review.
