# 01 · Trust and delegation

[Guide](../README.md) / [Video notes](08-sources.md)

An engineer asks a coding agent to track down a double shipment. The agent finds a retry loop and concludes that the retry caused the problem. That explanation sounds plausible. It leaves two questions unanswered. Did the retry actually deliver the same event twice? If it did, was the consumer supposed to handle that?

An engineer who has to reconstruct the investigation after each answer ends up doing much of the work again. Starting four more agents multiplies that burden.

## What the talk gets right

Tan compares monitoring every tool call with micromanaging a team. She presents her trust curve as a personal account. Her example of waking up to roughly 20 merged changes is the endpoint of that story. See [Tan, 01:28](https://www.youtube.com/watch?v=XALMxKMRFS8&t=88s), [Tan, 02:01](https://www.youtube.com/watch?v=XALMxKMRFS8&t=121s) and [Tan, 03:14](https://www.youtube.com/watch?v=XALMxKMRFS8&t=194s).

Treat each capability as a separate decision. A tool that can reproduce a bug reliably may still make poor decisions about migrations. A strong patch generator may be unreliable at deciding whether a customer needs a new release. Give each decision its own test.

| Capability | Evidence before expanding autonomy | A reason to narrow it again |
| --- | --- | --- |
| Investigate | The report identifies the exact version, data and code path | The agent claims causality from timing alone |
| Reproduce | A second person can rerun a failure from a clean checkout | Success depends on leftover state |
| Propose a patch | A regression check fails on the base and passes on the candidate | The patch silently changes the expected result |
| Open a pull request | The report names residual risk and includes reproducible commands | The agent hides unsuccessful runs |
| Merge a limited class of changes | Required independent checks, an accountable owner and a practiced recovery procedure exist | A rule misses a material regression or a check stops running |

These are proposed decision criteria. They are deliberately reversible. A team can benefit from reliable investigation while keeping every merge human-reviewed.

## Specify the business rule before the fix

Consider a warehouse that ships two units on event A and one on event B. The system starts with ten units. A queue can deliver the same event more than once.

| Delivery | Expected stock | Explanation |
| --- | ---: | --- |
| A, two units | 8 | First delivery of A |
| B, one unit | 7 | A distinct shipment |
| A, two units again | 7 | A retry of an already applied shipment |

The invariant is that each unique shipment affects the correct warehouse once during this replay. The example uses the pair `(warehouse, event_id)` to identify a shipment and assumes retries have identical payloads. Two warehouses may legitimately reuse an ID.

One more detail changes the entire design. If the sender instead issues corrections under the same ID, silently dropping a changed payload would lose a legitimate update. A domain owner has to decide whether the system rejects conflicts, accepts revisions or models corrections as new events. The lab leaves corrections outside its contract.

## Separate three kinds of evidence

1. **Observation.** The recorded input contains A, B, A. Stock ends at five.
2. **Hypothesis.** The consumer remembers only the most recent delivery. A duplicate immediately after A would be caught, while one after B would escape.
3. **Discriminating test.** Run A, A and A, B, A from separate clean states. If both fail, the hypothesis alone cannot explain the behavior.

The distinction matters because several implementations can produce five. An entirely missing duplicate check and a last-ID check look identical on the interleaved input. One more test distinguishes them.

## What to delegate first

Start with a task whose result you already know. Give an agent the initial report and access to the replay command. Withhold the answer. Ask it to identify which observations support its conclusion and what would disprove it.

If it proposes changes immediately, improve the instructions. If it cannot run the example, repair the environment. If it runs the example and reaches a wrong conclusion, add a case that separates competing explanations. These failures require different fixes.

[Next · Runtime verification →](02-verification.md)
