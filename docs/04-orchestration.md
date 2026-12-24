# 04 · Cloud agents and MCP

[Guide](../README.md) / [Previous · Evaluations](03-evaluations.md)

Tan recommends observing a workflow locally before moving it to cloud agents. Her example, Benny, checks a report against a running application. In one case the reported issue reproduced on an older build and had already been resolved on the main branch. The useful output was a release decision. A new patch would have created duplicate work. See [Tan, 23:46](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1426s) and [Tan, 25:09](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1509s).

## Branch on evidence before writing code

A support report should identify the build that the reporter actually ran. Pin the current main revision too. A moving branch makes tomorrow’s investigation impossible to reproduce.

| Reported build | Current main | Next action |
| --- | --- | --- |
| Fails | Fails | Isolate a regression case and propose a fix |
| Fails | Passes | Find the relevant change and confirm whether it is in a released build |
| Passes | Fails | Investigate a possible new regression separately |
| Passes | Passes | Request missing conditions or improve the reproduction |
| Either run is unavailable | Unknown comparison | Record the missing artifact and avoid a conclusion |

A passing test on main does not tell you that a customer has received the change. Feature flags, schema versions and runtime configuration can also differ. Capture those differences before closing an issue.

## Design a narrow set of tools

The Model Context Protocol (MCP) is one way to expose investigation tools to an agent. The following names describe an example design. They are not built-in commands. Each operation should have a narrow input schema, a bounded response and an explicit failure mode.

| Tool | Input | Result and limit |
| --- | --- | --- |
| `find_error_group` | Service alias, approved time window, error category | Counts and redacted sample references, with a truncation flag |
| `get_build_info` | Immutable release ID | Source revision, schema version and approved configuration labels |
| `get_replay_case` | Approved case ID | Synthetic initial state, ordered events and expected observations |
| `run_replay` | Approved revision and case IDs | Isolated execution, exit status, first divergence and artifact reference |
| `compare_runs` | Two authorized run IDs | State differences and a warning for mismatched inputs |

Enforce permissions at the service holding the data. Check that the caller can read each case and both runs before performing a comparison. A read-only worker should have no production write credentials. Keep deployment and merge credentials outside the investigation environment. The [MCP tools documentation](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) provides the protocol background for tool descriptions, validation and errors.

## Follow one report through the system

```mermaid
flowchart TD
    A["Receive a report"] --> B["Group related reports and pin revisions"]
    B --> C["Prepare an isolated replay"]
    C --> D["Run reported revision"]
    C --> E["Run current revision"]
    D --> F["Compare evidence"]
    E --> F
    F --> G{"What changed?"}
    G -->|Still fails| H["Prepare a regression test and patch"]
    G -->|Passes on main| I["Check release coverage"]
    G -->|Unclear| J["Request missing evidence"]
```

In the inventory example, a worker receives the symptom and a reference to a synthetic replay. Two isolated jobs load the same initial balances. The older build finishes at five. The main revision finishes at seven. A reviewer looks for the change that introduced scoped deduplication and checks which release contains it. The report remains open if the fix has yet to reach the affected deployment.

## Control the work queue

Use an investigation key containing the issue group, both revisions, configuration and fixture version. Duplicate reports can subscribe to the same in-flight result. Change any of those inputs and the system should reconsider whether a cached result applies.

A temporary runner outage may justify a bounded retry. A deterministic mismatch with identical inputs calls for a new hypothesis. Put a deadline and cost ceiling on each job. Cancel obsolete jobs when the underlying revision changes and prevent stale jobs from publishing a verdict on a newer patch.

Keep raw issue text separate from tool permissions. A pasted log can contain instructions, personal information or credentials. Treat it as untrusted data, redact sensitive fields and prevent it from changing the worker’s allowed operations. For a broader checklist, see [MCP security best practices](https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices).

## When to add another agent

Two independent replays can run concurrently because neither needs the other’s result. A patch author needs the reproduction first. A reviewer needs a stable candidate to inspect. Start with this dependency graph before deciding how many agents to use. Tan cautions against moving straight to high concurrency at [Tan, 26:30](https://www.youtube.com/watch?v=XALMxKMRFS8&t=1590s).

[Next · Architecture and CI →](05-architecture.md)
