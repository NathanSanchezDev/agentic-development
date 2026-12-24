# Find backend performance work from traces

Use when slow requests, expensive database calls or high-volume background work lack a clear starting point.

## What changed for Scott Cooper at Sentry

In [his November 2026 engineering write-up](https://blog.sentry.io/performance-wins-traces-coding-agent/), Cooper used an existing performance change to guide an MCP-assisted search for similar hot paths. He describes moving from manually supplying individual spans toward asking broader questions against trace data. Candidates included a source location and example trace. Query changes got separate checks against a read-only mirror. See the [change that skipped unnecessary updates](https://github.com/getsentry/sentry/pull/127329) and Sentry’s [Django performance review skill](https://github.com/getsentry/skills/blob/6bc9c0e69772c3511c424a063e78f396566927dd/skills/django-perf-review/SKILL.md).

## Investigate slow database queries using traces

1. Define the service, release, region, time window and authorized dataset. Record sampling policy and missing spans. Limit results to redacted aggregates plus references the reviewer can open.
2. Group by normalized operation. Record counts, total observed duration, distribution and error rate. Separate aggregate work from time on the critical path. Overlapping spans cannot simply be added to predict request latency.
3. Choose one candidate. Inspect a representative trace and map it to the deployed source revision. Check a competing explanation such as retries, cache misses or an instrumentation change.
4. Reproduce on an isolated fixture. Compare identical inputs, returned records and query counts before changing the implementation. For database work, use an approved test environment with explicit limits. A plan estimate alone cannot establish an improvement.
5. Compare matched windows after an authorized rollout. Watch tail latency, error rate and resource use. Preserve the prior path if the change needs reverting.

## Exercise

Use the [synthetic trace lab](../examples/traces/README.md). Predict the busiest operation and the operation with the highest mean duration before running it. They differ in this sample. The lab can tell you where to investigate. It cannot identify the user-visible critical path or prove the effect of a proposed fix.

**Keep or revert.** Require a measured reduction in the targeted cost, unchanged business results and no unacceptable regression in the other metrics. If sampling changed, repeat the comparison.

[Trace investigation](../skills/ad-investigate/references/trace-forensics.md) · [Performance playbook](../skills/ad-eval/references/perf-issue.md)
