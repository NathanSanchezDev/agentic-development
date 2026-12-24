"""Exercise the optional MCP server over actual stdio from another directory."""
import asyncio
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    from mcp.client.stdio import stdio_client
    from mcp import ClientSession, StdioServerParameters
except ModuleNotFoundError as exc:
    if exc.name not in ("mcp", "mcp.client"):
        raise
    ClientSession = None

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(ClientSession is None, "install integrations/requirements.txt to test MCP")
class HandbookMCP(unittest.TestCase):
    def test_round_trip(self):
        asyncio.run(asyncio.wait_for(self.exercise(), timeout=30))

    async def exercise(self):
        with tempfile.TemporaryDirectory() as cwd:
            config = StdioServerParameters(
                command=sys.executable, cwd=cwd,
                args=["-B", str(ROOT / "tools/handbook_mcp.py")],
            )
            async with stdio_client(config) as (reader, writer):
                async with ClientSession(reader, writer) as client:
                    await client.initialize()
                    tools = (await client.list_tools()).tools
                    self.assertEqual({t.name for t in tools}, {"search_handbook", "read_handbook"})
                    self.assertTrue(all(t.annotations.readOnlyHint for t in tools))
                    term = "slow database queries"
                    for tool, payload, args in [
                        ("search_handbook", {"query": term, "limit": 3}, ["search", term, "--limit", "3"]),
                        ("read_handbook", {"doc_id": "practices/traces"}, ["read", "practices/traces"]),
                    ]:
                        result = await client.call_tool(tool, payload)
                        self.assertFalse(result.isError)
                        expected = json.loads(subprocess.check_output(
                            [sys.executable, "-B", str(ROOT / "tools/handbook.py"), *args], cwd=cwd))
                        self.assertEqual(json.loads(result.content[0].text), expected)
                    for tool, payload in [("read_handbook", {"doc_id": "../README"}),
                                          ("search_handbook", {"query": "tests", "limit": 99})]:
                        self.assertTrue((await client.call_tool(tool, payload)).isError)
