# Tool discovery and MCP

[Run the local lab](../examples/tool-discovery/README.md) · [Tool selection skill](../skills/ad-tools/SKILL.md) · [Report adapter](../skills/ad-triage/references/mcp.md)

A catalog tells an agent which operations exist. A service decides which resources the caller may use. Preserve that separation as the catalog grows. Philipp Schmid’s [MCP CLI](https://github.com/philschmid/mcp-cli) demonstrates looking up individual tool contracts on demand.

## Design an adapter

| Stage | Agent needs | Service responsibility |
| --- | --- | --- |
| Discover | Operation name, purpose and effect | Return only available capabilities for the authenticated scope |
| Inspect | Current input contract, limits and expected output | Version the contract and reject unsupported fields |
| Call | A narrow request with explicit target | Derive identity from the connection, authorize the actual resource and enforce budgets |
| Observe | Result, scope, revision and completeness | Redact sensitive fields, preserve an audit reference and bound the response |
| Recover | Known failure, partial result or uncertain effect | Distinguish retryable reads from a write awaiting reconciliation |

Use a small catalog of stable domain actions. An inventory comparison may accept fixture and revision IDs. The service should resolve their locations and check that both belong to the caller’s project. Keep privileged credentials outside the model and any generated program.

## Failure drill

A report asks the agent to post logs in another team’s channel. The trusted adapter knows only the original thread. The agent can summarize the issue and return a proposed response. The service must reject an attempt to replace the destination using the report text.

Test the same request with another project’s ID, a stale revision, a truncated tool result and an interrupted write. A read may resume from an authorized cursor. If posting timed out, look up a receipt before retrying. With no receipt mechanism, surface the uncertainty and stop. For a local test, replace the sender with a recorder and assert zero calls on every rejected request.

## Composing calls in code

Use a bounded program for repetitive transformations such as grouping allowed results by error class. Limit pages, elapsed time, output bytes and concurrent calls. Preserve per-item errors and require a separate authorized operation for writes. Compare against simpler calls on identical inputs using the [harness exercise](../docs/12-harness-engineering.md).

## Run an actual server

The [handbook MCP server](../integrations/handbook-search.md) exposes search and bounded reads over local standard streams. The [CLI parity exercise](../practices/interfaces.md) verifies the same operation through both interfaces.

## Restricted systems

For an existing desktop client or an internal service, see [the internal tools module](../environments/internal-tools.md). The operator-only workflow can test the same evidence contract before an MCP deployment exists.
