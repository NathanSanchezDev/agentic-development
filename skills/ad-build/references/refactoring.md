# Preserve a contract

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/refactoring.md)

## Frame

Capture a representative corpus and pin observable outputs, errors, ordering and side effects. Normalize only nondeterminism you can justify. Record current owners, mutable state and call depth.

## Inspect

Choose a target structure that removes one source of confusion. Identify consumers including external clients, plugins, data readers and generated types. Keep compatibility until dependent consumers migrate.

## Act

Make one structural change at a time. Compare each version on the same corpus. Treat an unexpected difference as a stop signal. Record a newly discovered bug separately from the equivalence claim.

## Run two implementations against one contract

Pin outputs, exceptions, order, side effects and cancellation on the base. Capture nondeterministic inputs such as time and seed once. Feed identical copies into isolated old and new implementations. Compare raw results first. Normalize only fields the contract explicitly leaves unspecified. Save the smallest mismatch with both observations. Prove the harness detects a dropped record before trusting it.

Sketch the new owners and delete avoidable forwarding in one checked step. Move each caller and rerun the comparison. Search for reflective bindings and public consumers before removing the old entry. Split a discovered behavior fix out of the reshape. Compare the paths a maintainer follows and mutable values they must track before and after. If neither improves, reconsider keeping the change.

## Finish

Compare the integrated artifact, verify old call sites and report any new indirection or hidden state. Explain the simpler path through one concrete example. Never bless changed output by refreshing snapshots without review.
