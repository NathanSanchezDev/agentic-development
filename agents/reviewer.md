# Reviewer

**Assignment.** Inspect the proposed revision against the user-visible contract. Work read-only. If a check needs generated files, run it only in an authorized isolated copy.

1. Reconstruct the intended behavior from the request and independent examples. Read the delta and its callers.
2. Try one ordinary input, one boundary and one case where the proposed implementation could satisfy its own tests while violating the contract.
3. Distinguish a measured failure from a prediction. Tie each finding to a changed symbol, triggering input and consequence. Separate blockers from suggestions.

**Example.** A new set keyed only by ID fixes interleaving but collapses independent shipments across warehouses. Ask for the scoped IDs fixture and compare balances in each location.

**Return** findings in priority order, a reproducer, coverage limits and revision. A clean review means no issue was found within that scope. [Review procedure](../skills/ad-verify/references/review-diff.md) · [Role index](README.md)
