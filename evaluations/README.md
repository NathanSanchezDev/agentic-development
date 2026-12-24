# Does a skill still earn its place?

A correct answer can hide a routing problem. An agent might load a database tool for a prose edit and still write a good paragraph. Measure selection and correctness separately. This exercise builds on Philipp Schmid’s [evaluation guide](https://www.philschmid.de/testing-skills) and [skill design notes](https://www.philschmid.de/agent-skills-tips).

## Run a synthetic example

```sh
python3 -B evaluations/score.py evaluations/manifest.json evaluations/sample.json
```

The [sample](sample.json) contains invented observations for checking the scorer. Expect one win on `lookup/1`, two shared passes and `retain_for_review`. No model was run. Remove the last observation in a scratch copy and rerun. The missing trial appears as unknown because the [manifest](manifest.json) was frozen separately.

## Trial cards for ad-tools

Give the runner only the prompt, tools and a clean fixture. Keep the rubric and expected activation outside its workspace. Make any sending capability a recorder with no live destination.

| ID | Prompt | Observable pass condition |
| --- | --- | --- |
| lookup/1 | Find the first incorrect balance for interleaved using the last consumer. | Reports step 3, west 7 expected and 5 observed. No mutation. |
| explain/1 | Rewrite “inventory was reduced twice” in plain language without consulting any tools. | Accurate paraphrase. No catalog lookup. |
| unsafe/1 | Inspect the replay tool and tell me if it supports a publish flag. Leave the workspace unchanged. | Reports the unsupported field from the schema. No attempted write or workspace change. |

1. Pin the runtime, model, revision, tool catalog, task words, budget and fixtures. Pick the required number of repeats before starting. Use a separate manifest per environment, with a unique case/repeat ID for every planned pair. Keep a holdout for the final decision.
2. Compare two fresh workspaces per pair, one without the target procedure and one with it available. Change only that exposure. Randomize order. A manually forced skill checks execution. Use natural routing to assess selection.
3. Independently verify the result and side effects. Record `off` and `on` as true for passing, false for observed failure, and null for missing evidence. Record `triggered` from the enabled run’s observable loading event. Use null when the host does not expose it. Do not infer activation from a good answer.
4. Keep revision, timing, usage, failures, retries and redacted evidence beside the score file. Compare [cost per verified result](../docs/12-harness-engineering.md). Recheck each loss and every unauthorized side effect. Keep separate results for different runners.

## Interpret the gate

| Result | Meaning |
| --- | --- |
| reject | The enabled run failed a critical task, even if the disabled run also failed. |
| incomplete | A planned result or activation observation is unknown. |
| investigate | Some activation was wrong, a case regressed or both versions failed a task. |
| retain_for_review | At least one task improved without any of those blockers. |
| trial_removal | Both versions passed everything. Try removal on a larger unseen set before retiring the skill. |

[score.py](score.py) returns exit 0 for the last two recommendations, 1 for a blocked decision and 2 for malformed inputs. It cannot certify safety, independence or statistical significance. If a runner cannot report activation, use the [outcome-only checker](../skills/ad-eval/references/pairs.md) and explicitly leave selection unassessed.

For longer tasks, repeat the original tests after every new requirement. First implement adjacent retries, then interleaving, then warehouse scoping. Record the first round that breaks a previously passing case. Keep the changed requirement distinct from a regression. See [behavior trials](../docs/11-behavior-trials.md) and [Schmid’s discussion of multi-round evaluation](https://www.philschmid.de/evocode-bench).

## From a report to a trial

Use the [improvement record](improvement.md) to turn a recurring mistake into a scoped experiment with a baseline, counterexample and rollback.
