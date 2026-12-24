# 07 · Field guide

[Guide](../README.md) / [Previous · Delivery](06-delivery.md)

These templates turn the investigation and review ideas from [Tan, 20:23](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1223s), [Tan, 23:46](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1426s) and [Tan, 46:40](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2800s) into a small team exercise. They are original examples. Adapt the limits to the task.

## Task brief

Copy this into an issue before the first run.

```text
Symptom
  A repeated shipment appears to subtract inventory twice.

Contract
  Apply each (warehouse, event ID) once within a replay.
  Different IDs may have the same quantity.
  Escalate changed payloads under the same identity.

Allowed work
  Read the supplied case and run the local replay.
  Record evidence. No edits, external calls or production access.

Evidence requested
  Show starting state, input order and the first divergent step.
  Compare two causes with an experiment that distinguishes them.
  Include one control for valid work that must still happen.

Stop when
  A cause is isolated, required inputs are absent, or three
  distinct experiments have run. Report remaining uncertainty.
```

## Evidence report

A useful handoff lets a reviewer challenge the conclusion without repeating the entire investigation. Here is a worked example for the bundled lab.

| Field | Example |
| --- | --- |
| Candidate | `last` implementation in [replay.py](../examples/replay/replay.py) |
| Command | `python3 examples/replay/replay.py last` |
| Input | West starts at 10. A ships 2, B ships 1, A repeats. |
| First divergence | Step 3. Expected 7, observed 5. |
| Alternative considered | No deduplication at all would also produce 5. |
| Discriminating observation | Adjacent A, A ends at 8 under `last` and 6 under `all`. |
| Proposed change | Track every previously applied key for the entire replay. |
| Positive control | A valid second shipment with equal units still applies. |
| Boundary | This experiment covers one sequential process. |
| Remaining decision | Determine duplicate retention and conflicting payload policy before production use. |

In a real pull request include the base and candidate commit identifiers, fixture version and a durable reference to sanitized logs. Avoid pasting private payloads into an issue.

## Reviewer checklist

- [ ] The requirement comes from an agreed contract or an accountable owner.
- [ ] A known-bad implementation fails the new check for the intended reason.
- [ ] The proposed patch passes with the same inputs and expected results.
- [ ] A control demonstrates that legitimate work still happens.
- [ ] The patch preserves independent tests and approval rules.
- [ ] The result names unavailable dependencies and untested conditions.
- [ ] Someone owns the rollout, stop condition and any data repair.

## A first-week pilot

| Day | Work | Deliverable |
| --- | --- | --- |
| 1 | Select a recurring, low-impact issue with a known answer | One redacted report and a baseline measurement |
| 2 | Document the smallest reproducible setup | A second engineer can reproduce it from scratch |
| 3 | Observe one agent attempting the task | A list of concrete failures, each with evidence |
| 4 | Improve one tool or instruction and rerun paired trials | Results by case, including regressions |
| 5 | Review engineering time, unresolved cases and errors | A decision to expand, revise or stop |

If the pilot produces a trustworthy reproduction command and no autonomous patches, keep the command. It already removes a repeated handoff from the next incident.

## After a miss

Record the first place where the system could have detected the error. If it lacked evidence, improve the tool. If it misunderstood a policy, clarify ownership and add an example. If it violated an objective rule, add a check outside the agent’s control. If the rule itself was wrong, revisit the requirement before expanding the test suite.

[Next · Video notes and references →](08-sources.md)
