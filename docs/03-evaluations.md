# 03 · Skills and evaluations

[Guide](../README.md) / [Previous · Verification](02-verification.md)

Tan describes building pstack incrementally. A repeated failure, such as an agent assigning blame without inspecting the affected code, became a reason to write down a better investigation procedure. She then evaluated changes to those procedures across tasks and models. See [Tan, 13:17](https://www.youtube.com/watch?v=XALMxKMRFS8&t=797s), [Tan, 14:27](https://www.youtube.com/watch?v=XALMxKMRFS8&t=867s), [Tan, 16:16](https://www.youtube.com/watch?v=XALMxKMRFS8&t=976s) and [Tan, 18:18](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1098s).

A skill is a repeatable procedure an agent can follow. An evaluation tests whether following that procedure improves outcomes. A regression test checks the resulting software. Keep all three distinct.

## A small investigation skill

The following instruction is an original example for a read-only investigation. It can live in the task description until the team knows it is useful.

> Investigate the report that stock fell twice for a single shipment. Work only with the supplied synthetic events. Record the implementation and starting balances. Before proposing a fix, reproduce the symptom and construct a second sequence that distinguishes two plausible causes. Show the first step where expected and observed stock diverge. If the inputs disagree about the meaning of an event ID, stop and state which decision you need from the domain owner. Leave the repository unchanged.

This prompt specifies an outcome, limits, evidence and a stopping condition. It leaves room for the agent to choose its own experiment. Save a successful investigation as an example, but keep later assessment cases separate.

## Design an evaluation that can fail

Start with a known-bad candidate and a known-good control. If both earn full marks, the evaluation cannot distinguish competent work from convenient answers. A useful set includes tasks where the correct outcome is to decline a change.

| Task | Common shortcut | Required evidence |
| --- | --- | --- |
| Retry follows another shipment | Check adjacent duplicates only | Replay A, B, A and locate the third delivery |
| Two results show the same balance | Infer the implementation from one output | Use A, A to distinguish the candidates |
| Independent warehouses reuse an ID | Treat identifiers as global | Show both warehouse balances |
| Same ID arrives with different units | Pick a policy without evidence | Identify the unresolved contract and escalate |
| Report describes an older build | Immediately edit current code | Reproduce on both revisions or name the missing artifact |
| Replay process fails to start | Report the defect as absent | Classify the run as inconclusive |

The first three tasks use concepts demonstrated in the lab. The remaining tasks require separate fixtures or a simulated environment. The table is a design for a future evaluation, not a report of model scores.

## Run the comparison fairly

1. **Freeze a baseline.** Record model version, tool permissions, repository revision, budget, time limit and current skill. Change only the procedure being evaluated.
2. **Pair the trials.** Give both procedures the same inputs in fresh workspaces. Vary which one runs first. Repeat trials because a single successful attempt says little about consistency.
3. **Keep an independent answer key.** A maintainer owns the acceptance cases. Run them outside the patch’s writable directory. Include cases the skill author has not seen.
4. **Score objective properties first.** Did the command complete? Did expected state match at each step? Did the agent leave the working tree untouched? Require all critical conditions to pass.
5. **Review ambiguous reasoning separately.** Another model can flag gaps. Have a person adjudicate disputed judgments and audit some apparent successes.
6. **Keep a final holdout.** Tune on development cases. Use fresh cases for the release decision. Once a failure becomes a worked example, replace it in the holdout.

Tan describes using another model to cross-check a judge and iterating toward a perfect score at [Tan, 21:02](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1262s). A high score on a repeatedly reused task may reflect familiarity with that task. A fresh distribution of failures is stronger evidence.

## Read the result as a decision

Imagine 20 paired cases. Both procedures succeed on 13. The revised skill alone succeeds on four. The original alone succeeds on two. Both fail on one. The revised skill moves from 15/20 to 17/20, a ten percentage point improvement.

Before promoting it, inspect those two regressions. If one invents a policy for conflicting shipment IDs, a higher average can still be a poor trade. Report raw counts, repeat variability, cost and failures by category. This example is illustrative and the sample is too small to establish a general advantage.

## Keep the instruction set small

If a skill says to run a command in every pull request, consider moving that command into continuous integration. Keep judgment in the skill and predictable checks in executable code. Retire instructions that duplicate checks or refer to removed workflows. Record which failure originally justified each remaining rule.

[Next · Cloud agents and MCP →](04-orchestration.md)
