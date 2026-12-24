# 02 · Runtime verification

[Guide](../README.md) / [Previous · Trust](01-trust.md)

Tan describes trying to diagnose a slow React application from screenshots of a performance trace. The repeated handoff between engineer and agent made even a plausible hypothesis expensive to test. She built a way for the agent to operate the application and collect evidence itself. Then she discovered that the agent could launch the product without knowing how to reach the feature in question. See [Tan, 06:48](https://www.youtube.com/watch?v=XALMxKMRFS8&t=408s), [Tan, 08:13](https://www.youtube.com/watch?v=XALMxKMRFS8&t=493s) and [Tan, 09:50](https://www.youtube.com/watch?v=XALMxKMRFS8&t=590s).

Those are two separate engineering tasks. **Give the agent a way to act, then teach it where to look.**

## Write a feature map that starts with a user complaint

A feature map connects the words users use to an entry point, a reproducible action and an observable result. Tan describes including navigation, shortcuts and selectors in her map at [Tan, 11:02](https://www.youtube.com/watch?v=XALMxKMRFS8&t=662s) and [Tan, 12:21](https://www.youtube.com/watch?v=XALMxKMRFS8&t=741s). A backend service needs a similar map even when nobody clicks a button.

| Field | Desktop application example | Inventory service example |
| --- | --- | --- |
| Report | Opening the sidebar freezes the window | Stock falls twice for one shipment |
| Starting state | Known workspace, fixed data size, sidebar closed | Warehouse west has ten units |
| Entry point | Command to open the sidebar | Replay a named sequence of messages |
| Observation | Time to first usable frame, trace of blocked work | Stock after each message and emitted effects |
| Comparison | Same build settings, machine and dataset | Same starting state, identities and delivery order |
| Reset | Restore the workspace snapshot | Create a fresh store for each independent run |
| Failure to investigate | Selector has drifted or recording failed | Fixture missing or baseline cannot start |

Keep the map near the code that changes it. When a route, selector or message schema changes, run a smoke test that uses the documented entry point. A stale map can make an agent report a product defect when the only broken component is the test harness.

## A verification loop with an exit

```mermaid
flowchart TD
    A["Pin the input and base revision"] --> B{"Can the failure be reproduced?"}
    B -->|No| C["Record what is missing and stop"]
    B -->|Yes| D["Change one suspected cause"]
    D --> E["Replay the same input and controls"]
    E --> F{"Do all checks pass?"}
    F -->|Yes| G["Attach evidence for review"]
    F -->|No| H{"New evidence and budget left?"}
    H -->|Yes| D
    H -->|No| I["Escalate with the failed attempts"]
```

A timeout, missing dependency or unavailable test environment leaves the result **unknown**. Recording it as a pass corrupts every later decision about autonomy.

## Read the state transitions

Run the [replay lab](../examples/replay/README.md). The following states are for the west warehouse.

| Sequence | Apply every delivery | Remember the last ID | Remember every scoped ID |
| --- | --- | --- | --- |
| A, A | 8 → 6 | 8 → 8 | 8 → 8 |
| A, B, A | 8 → 7 → 5 | 8 → 7 → 5 | 8 → 7 → 7 |

Now change the second shipment to two units and give it a different ID. If an implementation deduplicates by quantity, the inventory stays at eight. The correct value is six. This is a useful **negative control** because it catches a fix that suppresses valid work.

Checking only the final balance also hides some failures. A consumer could subtract twice and later compensate. Stock would end at seven while two shipment notices had already gone out. In a real service, capture both the state history and the outbound effect identities. The lab checks stock at each step and deliberately leaves external side effects to integration tests.

## When the report is about latency

A trace can explain one slow execution. A performance claim needs repeated observations. Define the interaction, workload, environment, warm-up and end condition before editing code. Compare the base and candidate in alternating order on the same machine. Keep the raw measurements and inspect outliers.

For example, a sidebar may appear sooner because the patch delays fetching its rows until after the panel opens. Measure when the first row can actually be selected. Include an assertion that the correct row is present. Otherwise a blank panel wins the benchmark.

A reviewer should be able to answer four questions from the evidence. What changed? What stayed constant? Which observation would have contradicted the conclusion? What did the experiment leave untested?

[Next · Skills and evaluations →](03-evaluations.md)
