# Working inside a restricted organization

Use when a managed workstation, air gap, restricted source code, private package feed or limited permissions change what the assistant can see or run. This module applies to any language. Establish the rules of the actual project before choosing a model or integration.

## Determine the allowed workflow

| Access the team actually has | Useful work | Evidence to return |
| --- | --- | --- |
| No AI use permitted for this task | A person follows a local checklist and runs approved tests | Operator’s observations and the unresolved decision |
| Public learning only | Study a standalone public exercise when permitted. Keep internal code, identifiers and incidents outside that session. | A general test design, reviewed internally before use |
| Approved internal chat with no repository access | Explain a permitted minimal example or compare two approved observations | Hypotheses and the next question for the operator |
| Read-only project access | Trace a user action to a handler or endpoint and draft a test | File and symbol references, execution status and missing dependencies |
| Isolated build environment | Reproduce the original revision and test a candidate in separate clean workspaces | Exact configuration, controls, exit status and relevant output |
| Approved service integration | Request one scoped operation with a test identity | Resource, version, completion status and a reference to permitted evidence |

A tool’s presence does not authorize its use. Confirm the approved model endpoint, data categories, retention policy, artifact locations and whether tools may contact other systems. Treat prompts, logs, crash dumps, screenshots, generated indexes and support tickets as potentially sensitive. If a category is uncertain, keep it out of the assistant’s context until the organization resolves it.

## Separate people, data and execution

1. The engineer records the symptom and predicts two possible causes. Use only data permitted for the selected assistant.
2. The assistant proposes the smallest discriminating check. It should name the exact observation it cannot obtain.
3. An authorized operator runs that check on the affected version with a permitted test account. They review the output locally and release only approved fields.
4. The assistant or engineer compares results against a control and records the remaining uncertainty. A human operator’s result must be attributed to the operator.
5. The project owner decides whether to preserve the check. Keep production changes and approvals with the existing process.

### A useful handoff with no source transfer

For an internally approved exchange, ask for the number of actions, handler calls and outbound attempts in one synthetic case. One click, two handlers and two attempts suggests duplicate subscriptions. One click, one handler and two attempts moves the investigation downstream. If all you have is the final error, either explanation remains possible.

A minimal return record might contain `fixture=lookup-2`, `build=reference-B`, `actions=1`, `handlers=2`, `attempts=2` and `operator-run`. This is fictional. Review even aggregate fields against local policy. Do not export a real incident to reproduce this exercise.

## Offline is a deployment property

An internal endpoint can still depend on external identity, model downloads, tools or telemetry. Inventory those dependencies with the platform team. GitLab’s [offline deployment guide](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/offline_deployment/) is a concrete example of the infrastructure involved. It is specific to GitLab.

Repository instructions guide behavior. Enforce data boundaries with approved accounts, filesystem access, network controls and server policy. GitHub’s [content exclusion documentation](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion) discusses limits for third-party tools. A local MCP server can still return data to a cloud-backed client.

If installation is prohibited, read the approved Markdown copy directly. If an isolated handbook copy is permitted, use [local search](../integrations/handbook-search.md) against that copy. Avoid publishing an internal fork’s index or pointing the public handbook at a private directory.

## Practice to retain

Apply [Tan’s approach to observable evidence](lauren-tan.md) by writing one operator-run check with a known failure and a healthy control. Measure whether a second operator can repeat it without additional instructions. If the result changes with an undocumented machine setting, fix the [environment profile](profile.md) before adding more automation.
