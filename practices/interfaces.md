# Give a CLI and an MCP server the same core behavior

Use when a team needs both a reproducible terminal command and a discoverable agent tool.

## What changed for David Cramer and Sentry

In [MCP or CLI? Yes.](https://blog.sentry.io/mcp-or-cli/), Cramer describes combining both interfaces. A CLI can work with local files and shell pipelines. An MCP client can discover operations and use a managed connection. The [Sentry toolkit](https://github.com/getsentry/toolkit/blob/33288d3efa85d654970bba7dc13a613c21bcdfcc/README.md) contains a [shared MCP package](https://github.com/getsentry/toolkit/blob/33288d3efa85d654970bba7dc13a613c21bcdfcc/packages/mcp-core/README.md) and a [tool QA procedure](https://github.com/getsentry/toolkit/blob/33288d3efa85d654970bba7dc13a613c21bcdfcc/.agents/skills/mcp-qa/SKILL.md) that distinguishes command checks from client integration.

## Design a single operation

Write the domain function before either adapter. Define input validation, result fields, resource scope, errors and limits once. Avoid requiring a caller to parse terminal formatting. Give the CLI a stable machine-readable mode. Give the MCP adapter typed inputs and a clear statement of effects.

For a remote service, keep access checks at the authority that owns the resource. Never assume that a local CLI’s credentials may be forwarded to another process. For a local handbook, there is no account or outbound request. Both interfaces read approved documents.

## Exercise

Compare [the search implementation](../tools/handbook.py) with [the MCP adapter](../tools/handbook_mcp.py). Search for `missing environment setup` through the CLI. Repeat through an MCP client with the same limit. Compare IDs, ordering and a selected document. Verify an unknown ID returns an error instead of opening a file path.

The [protocol test](../tests/test_handbook_mcp.py) uses a real client over standard streams. A successful handshake and call establish transport compatibility with that SDK. Whether a model selects the tool appropriately is a separate [behavior trial](../evaluations/README.md).

**Keep or revert.** Keep both interfaces if each serves a real workflow and the same contract tests pass. If a second adapter starts duplicating business rules, move that logic back to the shared operation.

[Set up the server](../integrations/handbook-search.md)
