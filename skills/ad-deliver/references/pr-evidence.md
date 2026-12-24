# Build a review packet

Choose the target branch and record the head revision. Read the complete branch delta since the merge base. A final cleanup commit can hide behavioral changes from earlier commits.

Use a short packet with these fields.

| Field | Example |
| --- | --- |
| User effect | Interleaved duplicate shipments stop reducing stock twice |
| Scope | In-memory replay for one process lifetime |
| Proof | A, B, A ends at seven. Equal IDs in different warehouses both apply. |
| Compatibility | No persistence schema changes |
| Outstanding risk | A process restart forgets receipts |
| Recovery | Restore the prior consumer and reconcile any affected balances separately |

Replace illustrative claims with evidence from the actual head. Mark skipped checks and link only permitted artifacts. Follow [PR preparation](opening-a-pr.md) for publication. Rebuild the packet after a rebase, changed target or regenerated result.

[Parent skill](../SKILL.md) · Adapted conceptually from [pr in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/pr.md).
