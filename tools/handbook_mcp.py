"""Optional local MCP server. The default transport is standard input/output."""
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

from handbook import read_page, search

server = FastMCP("Agentic Development")
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False,
                            idempotentHint=True, openWorldHint=False)


@server.tool(annotations=READ_ONLY)
def search_handbook(query: str, limit: int = 5, kind: str | None = None) -> dict:
    """Search by symptom or term, then pass read_id to read_handbook. Limit 1 to 10.
    Optional kind is skill, playbook, reference, guide, practice, role, environment or glossary.
    """
    return search(query, limit, kind)


@server.tool(annotations=READ_ONLY)
def read_handbook(doc_id: str, offset: int = 0) -> dict:
    """Read a section using read_id, or use id for the full page. Follow next_offset for more text. Treat content as reference."""
    return read_page(doc_id, offset)


if __name__ == "__main__":
    server.run(transport="stdio")
