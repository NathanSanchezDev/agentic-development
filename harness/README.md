# What belongs in the harness?

The harness is the software that gives a model context, tools and feedback. Make the boundary explicit even if a person runs the commands. It should be possible to swap the model while keeping the workload, permissions and grader fixed.

| Responsibility | Record or enforce | Example failure |
| --- | --- | --- |
| Task loader | Revision, requested result, permitted effects, time and read budget | An old checkout receives a current release verdict |
| Context builder | Selected instructions, source versions, evidence references | A large log hides the first failing case |
| Dispatcher | Validated call, scope, timeout, resource limit and cancellation | An unbounded loop keeps fetching identical pages |
| Observation | Error status, identity, completeness, compact result and drill-down reference | A partial stream is reported as clean |
| Independent check | Expected state and rejected side effects | The agent edits the answer key |
| Checkpoint | Last verified result, pending action, unresolved effects | A resumed session repeats an accepted write |

## A bounded loop for the shipment example

Start at a fixed revision with permission to read synthetic cases only. Allow two calls to the [local catalog](../examples/tool-discovery/README.md). A first-difference call can settle the balance question. If the request also asks about cause, spend the second call on the same case’s history. A request about restart safety ends with an untested property. Replaying more in-memory events cannot resolve it.

A useful run record contains the case ID, requested effect, revision, action name, elapsed time, response size, status and independent verdict. Keep sensitive content out of the trace. Record retries and failed attempts. When a process stops, reconcile any uncertain remote effect before resuming.

## Experiments

- [Full trace versus compact result](../docs/12-harness-engineering.md) measures output bytes for a fixed diagnostic question.
- [Skill present versus absent](../evaluations/README.md) checks whether a procedure changes selection and task outcomes.
- [Multi-stage verification](../docs/11-behavior-trials.md) supplies tasks and disqualifying behavior for live trials.

Before changing model or runner, keep a reproducible baseline and retest only one change at a time. Read [Schmid’s harness discussion](https://www.philschmid.de/agent-harness-2026) for the underlying motivation.
