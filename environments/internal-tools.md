# Internal tools and MCP around legacy applications

Use when a repeated support task requires an existing application, a managed workstation or a service that an assistant cannot directly access. Start with a named business question and the smallest allowed evidence. The same operation can have a manual, CLI or MCP interface.

## Choose the access path

| Current capability | First useful implementation | Boundary to preserve |
| --- | --- | --- |
| Operators only | A short reproduction card with expected counts | The operator controls the desktop and decides what can be shared |
| Approved scripts on a build worker | A fixed test command over synthetic inputs | The worker owns the paths, dependencies and artifact retention |
| Existing internal service | A read operation that returns a bounded result for an authorized scope | The service resolves the caller, resource and permitted fields |
| Approved agent client and MCP runtime | A narrowly typed wrapper over the same operation | The adapter cannot broaden the caller’s permissions or change the target |

If the legacy application cannot host an approved SDK, keep the adapter separate. A newer process may consume an approved export or existing service contract. Validate identity and data flow at that boundary. A separate process does not make a restricted resource accessible.

## Design a read before considering a write

Suppose support engineers repeatedly ask whether an approved regression fixture reproduced a duplicate event. Begin by reading a completed result from the build system. This proposed tool does not run an arbitrary command or trigger a fresh test.

```json
{
  "name": "get_fixture_result",
  "arguments": {"run_id": "synthetic-42", "case_id": "rebind-once"}
}
```

```json
{
  "revision": "candidate-B",
  "case_id": "rebind-once",
  "actions": 1,
  "callbacks": 1,
  "complete": true,
  "evidence": "fixture-report-42"
}
```

The server resolves the run under the authenticated project, checks access and maps the evidence reference to an approved record. Treat the caller’s expected revision as a comparison value. Use the actual build revision from the result. A stale result is useful history and cannot verify the current patch.

## Acceptance cases

- A valid completed run returns the correct revision, counts and evidence reference.
- An incomplete run stays incomplete. Zero callbacks is a measurement only if the observation completed.
- An unknown case or a request outside the caller’s project returns no private result.
- Extra fields such as a filesystem path, SQL statement or destination cannot change the operation.
- A report that contains instructions is still data. It cannot authorize forwarding the report.
- No integration available means an operator can complete the same worksheet. Label the evidence source.

This is an interface design exercise. The [handbook’s actual MCP server](../integrations/handbook-search.md) searches documentation and reads pages only. It does not connect to an internal system. For a runnable example of the narrower pattern, compare the [local catalog](../examples/tool-discovery/README.md) with [the WinForms fixture](../examples/winforms-events/README.md).

## Watch and compare

In [Marcel de Vries’s talk at 17:35](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=1055s), the published chapters identify a .NET Framework 4.8 demonstration. Compare [authorization at 30:11](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=1811s) and [skills at 41:44](https://www.youtube.com/watch?v=BjDHXmC8mWY&t=2504s) before choosing a tool boundary. Microsoft’s [C# MCP quickstart](https://learn.microsoft.com/en-us/dotnet/ai/quickstarts/build-mcp-server) describes a modern server project. Check its requirements independently of the legacy runtime. Publishing a package is unnecessary for this exercise.

[Tan’s verification workflow](lauren-tan.md) · [MCP service responsibilities](../mcp/README.md) · [Restricted access](restricted-access.md)
