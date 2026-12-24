# Preserve a lesson from a run

Find a point where missing knowledge changed an engineering decision. Keep the smallest observation that would have prevented it. Exclude raw conversations, credentials and one-time local paths.

| Recurring observation | Durable home | Check |
| --- | --- | --- |
| A retry corrupts stock | Executable regression test | Broken consumer fails |
| A reviewer needs a version constraint | Dependency guide with source | Probe on the supported release |
| Three tasks need the same judgment | Scoped skill | Matching and unrelated prompts |
| One workstation lacks a tool | Local setup notes | Clean install succeeds |

Write a proposed diff, scope, owner and recheck event. For shared instructions include the case that should remain unaffected. Apply only within the requested scope. After a model or dependency upgrade, compare the same held-out cases with the rule removed. Retire guidance when the result and risk stay acceptable across supported environments. Preserve enforced invariants.

**Example.** Replace “be careful with retries” with the failing A, B, A test. Keep the separate decision about how long to retain receipts visible to the service owner.

[Parent skill](../SKILL.md) · Adapted conceptually from [revise-session in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/revise-session.md).
