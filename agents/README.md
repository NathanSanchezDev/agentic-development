# Three roles for an investigation

A role defines what someone may inspect, what they should return and when to stop. One person or one assistant can follow these in sequence. Record who actually did the work. A second pass in the same session is self-review.

| Role | Input | Evidence to return | Stop when |
| --- | --- | --- | --- |
| [Explorer](explorer.md) | A narrowly scoped question and revision | A short path from input to effect | A runtime claim needs an observation |
| [Reviewer](reviewer.md) | A proposed change and its contract | Prioritized findings and counterexamples | The revision changes or evidence is missing |
| [Browser verifier](browser-verifier.md) | A test identity and a permitted UI flow | A visible before and after plus a control | The next action exceeds the test scope |

## Handoff

Record the question, revision, permitted effects, evidence location, remaining uncertainty and next owner. A handoff never expands access. If the reviewer needs to modify a fixture, send that task back to the implementer and arrange a fresh review.

Example handoff for a replayed shipment.

> At revision R, the last consumer compares only the prior key. The interleaved fixture ends west at five while the contract expects seven. Review the scoped replacement against equal IDs across warehouses. Restart behavior remains outside this fixture. No writes requested.

Role boundaries are adapted from the [roles in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/tree/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/subagents).
