# Make a large tool catalog searchable

Use when a model receives many schemas before it knows which capability it needs, or chooses a misleadingly similar operation.

## What changed for Matt Carey at Cloudflare

Carey’s [Code Mode account](https://blog.cloudflare.com/code-mode-mcp/) explains how Cloudflare moved API discovery and composition behind a small interface. Its [public MCP server](https://github.com/cloudflare/mcp/blob/d254d8becc90fc22dae3205765f84ea766939c1b/README.md) lets callers search an API description and perform operations using code. The important decision for this handbook is how to avoid loading every definition up front.

## Apply the idea narrowly

For a knowledge base, two operations suffice. Search returns ranked IDs, titles, excerpts and document paths. Read accepts a catalog ID and returns a bounded page of text. The handbook has no use for an execution endpoint. Documents can describe commands without granting permission to run them.

1. Begin with a question a developer actually asks, such as “which instruction keeps causing unnecessary tool calls?”
2. Search for the symptom. Inspect the first few titles and summaries. Fetch only the strongest match. Follow a second link when the first page identifies a missing decision.
3. If a query fails, record the words the developer used, the expected source and the distracting result. Add a search test before changing labels or ranking.
4. For an actual service catalog, check the selected schema and resource scope again at call time. A matching name alone cannot establish the effect of a tool.

## Exercise

Use the CLI to search for `MCP tool discovery` and `MCP trace performance`. Compare the top results. A useful search should lead to different decisions even though the two queries share a protocol. Then try an unknown term. No match is preferable to an unrelated recommendation.

**Keep or revert.** Track first useful hit, number of reads, missing critical references and final task success on unseen queries. Review regressions after each change. A small first response can be expensive if it forces many follow-up calls.

[Tool discovery lab](../examples/tool-discovery/README.md) · [Search interface](../integrations/handbook-search.md)
