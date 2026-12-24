# Engineering principles

The [24 decision rules](../skills/agentic-dev/references/principles.md) adapt Lauren Tan’s pstack. Use the rule that affects the next action. Here is how those rules interact with Philipp Schmid’s work on tool design and evaluation.

| Decision | Principle | Evidence that changes the decision |
| --- | --- | --- |
| Delegate a task | Give a verifiable outcome and an effect boundary | An ambiguous destructive action sends the task back for clarification |
| Diagnose a report | Test competing explanations | Adjacent retries pass while interleaved retries fail |
| Add a tool | Expose information needed for the next choice | A balance difference reveals the symptom but omits which event caused it |
| Add a standing instruction | Preserve a demonstrated improvement | A matched trial prevents a repeated mistake on held-out tasks |
| Remove an instruction | Check for regressions where it mattered | A rare critical failure blocks removal even when routine cases pass |
| Publish a result | State what was measured and what remains unknown | A finite replay supports a claim about its corpus only |

## Practice

Imagine a successful test that verifies a response code while ignoring a duplicated debit. Pick one rule from the decision guide. Rewrite the acceptance criterion around the balance, include a legitimate second purchase and explain whether the check belongs in a standing prompt or an executable test.

[Trust and delegation](../docs/01-trust.md) · [Skill evaluation](../evaluations/README.md) · [Sources](../attributions/README.md)
