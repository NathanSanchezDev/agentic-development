# Choosing an agent workflow

Start with the cheapest process that can expose the important failure. On the shipment example, a direct replay can answer whether a specific input fails. Deciding which test to add may require investigation. A larger model or another agent adds little to a deterministic comparison.

| Pattern | Choose it when | Example | Failure to guard against |
| --- | --- | --- | --- |
| Deterministic pipeline | Inputs, checks and order are known | Generate, replay, compare | A dropped case creates a false pass |
| Routing | Different requests require different authority | Explain a defect versus change the consumer | A request for a diagnosis starts a write |
| Planning | A dependency can invalidate later work | Verify receipt identity before designing storage | A long plan hides an untested premise |
| Tool use | Evidence lives outside the current context | Fetch the first divergent step | Truncated output is treated as complete |
| Reflection | A check exposes a specific error | Replace a weak duplicate test with an interleaved one | Repeated retries teach nothing new |
| Parallel inspection | Independent checks share a fixed snapshot | Review storage and client compatibility separately | Both reviewers assume the other checked rollback |
| Handoff | The next decision needs different privileges or expertise | Pass a verified change to a release owner | A stale revision inherits previous approval |

## Work through a report

1. Route “why did this happen?” to the [explorer](../agents/explorer.md). Pin the version before starting.
2. Use the [catalog](../examples/tool-discovery/README.md) to obtain the first mismatch. If the question concerns cause, fetch the case history.
3. Run an independent control. If both the broken and intended implementations pass, revise the test before judging a fix.
4. For an authorized repair, change the smallest decision and repeat the original check. Send a [review packet](../skills/ad-deliver/references/pr-evidence.md) with the exact revision.
5. If a new observation contradicts the assumed contract, stop the repair and bring the disputed rule to the owner.

The [agent pattern notebook](https://github.com/philschmid/gemini-samples/blob/8fbb1f64cde91c5fe4a7b6544f829f16e60173c2/guides/agentic-pattern.ipynb) in Philipp Schmid’s examples provides a provider-specific implementation to compare with this decision table.
