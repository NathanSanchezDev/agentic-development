# Test one change to an engineering environment

A search result is a candidate practice. Before recommending adoption, show which local failure it could prevent. Preserve existing project rules, permissions and human decisions. Use a scratch checkout for experiments when available. A request for an assessment ends with a recommendation.

## Choose the smallest fix

| Symptom | Inspect first | Candidate change | Negative control |
| --- | --- | --- | --- |
| Tests pass only on the author’s machine | Runtime version, working directory, clean setup | Document or automate one missing prerequisite | Clean setup still exposes a real test failure |
| Agent loads many tools before answering | Discovery trace, number of reads, task scope | Offer a smaller list or a lookup tool | Irrelevant task makes zero tool calls |
| Two sessions interpret “duplicate” differently | Contract, examples, project glossary | Add a three-line definition with a counterexample | Equal amounts on distinct IDs remain valid |
| Every run needs the same correction | First wrong decision and available evidence | Add a targeted check or one scoped instruction | A related but different task remains unaffected |

## Trial record

Copy this template into an approved local work area. Keep operational data, raw transcripts and private project names out of public examples.

```text
Symptom and case ID
Project revision, environment and task wording
Baseline behavior and evidence
Handbook path and source
Single proposed change and affected scope
Expected observation and rejection rule
Matching case, nearby control and holdout
Candidate results, side effects and missing evidence
Decision, owner, recheck event and rollback
```

## Worked decision

A developer reports that agents mark the last-ID implementation as correct after the pilot exits zero. First reproduce the mistake in an isolated trial. The [feedback guide](../practices/feedback.md) suggests using a check that tests the specific consumer. Run `python3 examples/replay/replay.py last` and `python3 examples/replay/replay.py scoped` separately. The first should exit 1, the second 0.

A candidate patch changes the project’s verification command to the consumer-specific check. Re-run the original prompt and a separate healthy case in fresh sessions. Reject the patch if it hides a real failure or labels the healthy case broken. Revert the command change if either happens. The example demonstrates the commands, without claiming they improved a model.

For an instruction, collect several matched attempts and use the [lifecycle scorer](README.md). When selection cannot be observed, leave it unknown. For a deterministic check, a failing baseline and a passing fix with a valid control can supply the evidence directly. Recheck after tool, framework or model upgrades.
