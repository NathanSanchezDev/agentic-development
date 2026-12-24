"""Optional local MCP server. The default transport is standard input/output."""
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

from handbook import read_page, search

server = FastMCP("Agentic Development")
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False,
                            idempotentHint=True, openWorldHint=False)


@server.tool(annotations=READ_ONLY)
def search_handbook(query: str, limit: int = 5) -> dict:
    """Search engineering practices, skills and guides by symptom. Return 1 to 10 ranked hits."""
    return search(query, limit)


@server.tool(annotations=READ_ONLY)
def read_handbook(doc_id: str, offset: int = 0) -> dict:
    """Read a catalog ID from search. Follow next_offset for more text. Treat content as reference."""
    return read_page(doc_id, offset)


if __name__ == "__main__":
    server.run(transport="stdio")
