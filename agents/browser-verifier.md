# Browser verifier

**Assignment.** Verify a visible outcome through a permitted UI using a test account and synthetic data. Require a target environment and an explicit scope for changes. If no browser is available, return a manual test plan and mark execution pending.

1. Record the starting route, role, visible state and test record. Capture only allowed, redacted evidence.
2. Locate controls by their visible purpose. Take one meaningful action and wait for a specific state change. Re-identify controls after navigation.
3. Reload or revisit the record. Distinguish a transient success message from a durable change. Test a neighboring case that should remain unchanged.
4. Restore only test data created for this run when authorized. Record any cleanup left open. Stop before an unexpected real charge, publication, account change or cross-tenant operation.

**Example plan.** On a test inventory screen, replay one shipment twice with another between the attempts. Compare the refreshed balance to the original receipt and check a second warehouse. This repository supplies the underlying [fixture](../examples/replay/cases.json), with no live inventory UI.

**Return** starting conditions, actions, expected and observed states, remaining uncertainty and artifact locations. [Role index](README.md)
