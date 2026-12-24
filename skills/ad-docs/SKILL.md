---
name: ad-docs
description: "Create or verify a runnable tutorial, task guide, API reference or troubleshooting page. Use for durable documentation with evidence, skip for a quick explanation."
---

# Write documentation someone can check

Choose a reader and the action they need to finish. If the user only needs a brief explanation, use [ad-explain](../ad-explain/SKILL.md). For conflicting upstream claims, use [ad-research](../ad-research/SKILL.md).

## Verify the page

1. Identify the starting directory, tested revision, prerequisites, permissions and starting state. Separate setup from the operation that changes data.
2. Choose one [page shape](references/pages.md). Lead with the observable result. Include runnable inputs, expected output and a likely failure.
3. Follow the page literally in a fresh scratch area. Record skipped steps. Check paths, sample data, links and the first recovery step. Use synthetic values. Never publish private logs.
4. Remove assumptions you needed from the author’s session. Assign a change trigger such as a flag rename, schema migration or new minimum supported version.

Deliver the page, the checks actually performed and any unverified step. Never present illustrative output as a measured result.

Inspired by the [documentation skill in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/skills/docs-writer/SKILL.md).
