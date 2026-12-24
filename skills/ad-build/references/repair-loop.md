# Repair a failing suite

Capture the exact command, revision, environment and first failing assertion. Establish a baseline before changing fixtures or dependencies.

1. Group failures by earliest common cause. Separate unavailable setup, nondeterminism, a changed contract and an implementation defect. A missing database cannot establish a logic error.
2. Pick a small reproducer and a neighboring case that should still pass. Compare the expected value with an independent contract. If the contract is unclear, preserve the assertion and flag the decision.
3. Apply one scoped fix when authorized. Rerun the reproducer, neighbor and broader suite. Record every failed attempt. A passing retry alone leaves a flaky test unresolved.
4. Stop at the agreed attempt limit or after two unchanged failures without new evidence. Return the smallest failing input and next discriminating check. Avoid weakening assertions or hiding failures behind skipped tests.

**Exercise.** Compare last-ID and scoped consumers using the same interleaved case. The scoped consumer must also pass the equal-quantity case. Treat intentionally broken teaching examples as controls and leave them intact.

[Parent skill](../SKILL.md) · Adapted conceptually from [test-and-fix in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/test-and-fix.md).
