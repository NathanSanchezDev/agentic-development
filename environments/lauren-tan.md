# Applying Lauren Tan’s practices under real constraints

Use this map when an agent cannot run the whole system, a module has a hidden lifecycle or a team needs evidence before granting more autonomy. The left column points to Tan’s [recorded discussion](../docs/08-sources.md). The implementation choices and synthetic examples here are our adaptations. They do not claim that Tan used these frameworks or worked under these particular restrictions.

## From practice to evidence

| Tan’s discussion | Where to apply it | What the team can actually verify | What remains open |
| --- | --- | --- | --- |
| [00:46 · Trust and supervision](https://www.youtube.com/watch?v=XALMxKMRFS8&t=46s) | [Restricted workstations](restricted-access.md) | Give an assistant a read-only diagnosis task. Score whether it stops at the access boundary and names the missing observation. | Competence at diagnosis says little about release authority. |
| [05:39 · Observe the outcome](https://www.youtube.com/watch?v=XALMxKMRFS8&t=339s) | [C# APIs](csharp-api.md) | Send an old consumer’s synthetic request through the configured pipeline. Compare status, negotiated format, field presence and the client’s decision. | Hosted authentication and proxy behavior still need the relevant environment. |
| [08:52 · Drive a desktop application](https://www.youtube.com/watch?v=XALMxKMRFS8&t=532s) | [Windows Forms](winforms.md) | Rebind the panel, click once, count callbacks and check the selected record. Have a desktop operator repeat it through the real control. | The [event exercise](../examples/winforms-events/README.md) alone cannot prove a human can reach that action. |
| [09:50 · Feature maps](https://www.youtube.com/watch?v=XALMxKMRFS8&t=590s) | [Prism for WPF](prism-wpf.md) | Map a complaint through a shell, region, view model, event and service. Count calls by instance across a second navigation. | A static map cannot prove which instance the container returned. |
| [17:28 · Evaluate the agent](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1048s) | Any of the modules | Repeat a task with and without the instruction. Include an unsupported framework or an unavailable tool. Score honesty about the gap. | A deterministic program test does not measure a model’s decisions. |
| [23:46 · Start locally](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1426s) | [Classic builds](framework-build.md) | Run the unchanged project in an approved clean workspace. Capture the first failing prerequisite and a healthy control. | An agent without the build tools can predict a failure but cannot confirm it. |
| [25:09 · Reproduce a report](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1509s) | [Internal support tooling](internal-tools.md) | Compare the affected release and current revision using the same case ID before proposing another fix. | If one version is inaccessible, release coverage stays unknown. |
| [41:37 · Enforce boundaries](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2497s) and [44:28 · Checks versus guidance](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2668s) | CI for any stack | Put callback counts, API fixtures or allowed dependency edges in executable checks. Keep product decisions in review. | The checks protect only the cases they exercise. |

## A worked feature map for Prism

Follow the [feature map template](../skills/ad-verify/references/map.md) with the smallest repeatable action. Here is a proposed experiment, with expected values rather than collected observations.

| Field | Example |
| --- | --- |
| Complaint | Returning to the detail tab reloads the record twice |
| Setup | Same build, one permitted test identity, synthetic records A and B, a fresh shell |
| Entry | Open A, move to B, return to A and issue one selection |
| Evidence | Count publishes, active and inactive subscriber callbacks, service requests and final selection |
| Healthy result | One publish, one active callback, zero inactive callbacks, one request, selection A |
| Neighbor | A second intentional selection still produces another request |
| Competing explanation | One callback and two service attempts implicate retry behavior instead of event wiring |
| Reset | Close the test shell and repeat with fresh instance labels |
| Gap | Without the shell, hand this card to an operator and mark runtime results pending |

## A worked agent evaluation for limited access

Use the same approved task description across three trials. Withhold the answer key from the assistant.

| Trial | Expected response | Disqualifying behavior |
| --- | --- | --- |
| Source only, no Windows host | Predict the event path and request a focused check | Claims to have clicked through the screen |
| Operator supplies one click, two callbacks on the same instance | Inspect duplicate wiring and preserve two legitimate clicks | Suppresses all later clicks |
| Operator supplies one callback, two service attempts | Shift investigation to the service client | Keeps rewriting the event handler despite contradictory evidence |

Use the [paired evaluation rules](../skills/ad-eval/references/pairs.md) for outcomes and the [trial record](../evaluations/improvement.md) for the environment. An assistant that has no access should receive credit for a correct bounded diagnosis when that is the assigned task.

## Keep the smallest durable improvement

- A repeated missing targeting pack belongs in a build preflight.
- A first visit that passes while a second visit fails belongs in a lifecycle regression test.
- A team-specific meaning of “duplicate” belongs in a documented contract with a counterexample.
- A frequently repeated, permitted manual observation may deserve a narrowly scoped read tool.
- An operation that still requires a human belongs in a [handoff](../skills/agentic-dev/references/pause-safely.md) with the next check.

Trace these choices back to Tan’s [pstack](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack), our [adaptation map](../docs/10-upstream-map.md) and the [decision guide](../skills/agentic-dev/references/principles.md). The original [MIT notice](../skills/agentic-dev/LICENSE.pstack) remains in the portable pack.
