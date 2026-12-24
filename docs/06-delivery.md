# 06 · Delivery, cost and risk

[Guide](../README.md) / [Previous · Architecture](05-architecture.md)

Tan reports a month with roughly 1,000 pull requests and describes deliberately splitting changes into small units. She also describes more than 600 pull requests of architectural work and acknowledges having access to effectively unlimited tokens. See [Tan, 04:36](https://www.youtube.com/watch?v=XALMxKMRFS8&t=276s), [Tan, 34:02](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2042s), [Tan, 36:59](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2219s) and [Tan, 48:21](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2901s).

Those details change the interpretation. One team might apply a refactor in a single change. Another might migrate 50 features independently so a regression is easier to revert. The second approach produces 50 times as many pull requests. That arithmetic says little about the value delivered.

## Measure from report to verified outcome

Choose an issue group as the unit of work. Link all attempts, retries, pull requests and releases to that group. Count an issue only once when the affected behavior is verified in the intended environment. Track issues already fixed on main separately so that useful triage is visible.

| Metric | Definition | What to inspect when it changes |
| --- | --- | --- |
| Time to reproduce | Median and 90th percentile from report to a repeatable failure | Queue wait, environment startup, missing artifacts |
| Human effort | Active investigation and review minutes per resolved issue | Time spent redoing an agent’s work |
| False closure rate | Incorrect closures divided by independently checked closures | Missing test cases or incorrect version comparisons |
| Regression rate | Released changes causing a verified regression within a defined window divided by eligible released changes | Case mix, late discovery and attribution |
| Cost per verified resolution | Cost of all attempts, runners and human time divided by verified resolutions | Repeated calls, unproductive loops and failed jobs |
| Unresolved fraction | Reports still open at a fixed age divided by reports old enough to qualify | Difficult cases excluded from completion metrics |

Always publish counts with percentages. Group cases by difficulty and risk before comparing teams or time periods. A change in ticket mix can look like a productivity gain even if every individual workflow is slower.

## Work through the economics

Consider a hypothetical pilot covering 40 comparable reports. Both workflows deliver 32 verified resolutions during the observation period. Labor is valued at $90 per hour. The totals include time spent on failed investigations.

| Cost | Manual | Agent-assisted |
| --- | ---: | ---: |
| Human effort | 24 hours × $90 = $2,160 | 12 hours × $90 = $1,080 |
| Model and runner costs | $0 incremental | $360 |
| Allocated setup and maintenance | $0 incremental | $320 |
| Total | $2,160 | $1,760 |
| Cost per verified resolution | $67.50 | $55.00 |

The estimated saving is $400 for that batch. At the same cost, resolving only 26 cases would raise the assisted cost to about $67.69 per resolution. The six missing resolutions also leave a backlog. A cost report should show both effects.

Before expanding a pilot, estimate the cost of a missed defect. One incident requiring six extra engineer-hours at the same rate costs $540 before accounting for customer impact. That alone would exceed this batch’s estimated savings. These figures are examples, not financial results from Tan’s team.

## Decide who can approve the change

| Change | Suggested initial policy | Evidence to retain |
| --- | --- | --- |
| Fix a typo on an ordinary documentation page | Eligible for automatic merge after a narrow diff check | Rendered diff and link results |
| Add a test without changing expectations | Review the first examples and verify that the test can fail | Failure against a known-bad implementation |
| Refactor isolated code | Require a reviewer until equivalence is well understood | Before and after behavior, performance and rollback |
| Change retry or identity semantics | Require the service owner | Replay matrix, crash tests and migration implications |
| Modify access policy, deployment workflows or irreversible data operations | Require the responsible specialist and separate authorization | Scope, independent review and recovery plan |

A documentation extension alone is a poor classifier. A Markdown file might contain instructions consumed by an agent or commands used in a release. A test-only patch might disable assertions. Inspect the actual effect before assigning a lower risk category.

## Roll out in stages

Start in observation mode. Let the agent produce a verdict without acting on it and compare that verdict with an independent investigator’s result. Move to draft pull requests once repeated evidence supports the transition. Introduce automatic merges only for a well-defined, reversible class if that saves meaningful review time.

For the inventory example, compare candidate and current decisions on an isolated copy of the same input. Suppress outbound effects during comparison. Define who can halt the rollout and what discrepancy will trigger that action. Any unexplained loss of a legitimate shipment warrants stopping the trial.

A rollback can restore executable code while leaving stock balances incorrect. Keep enough information to identify affected shipments and reconcile persisted state under human supervision. Treat data recovery as a separate operation.

[Next · Field guide →](07-field-guide.md)
