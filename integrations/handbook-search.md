# Search the handbook from any project

Use the handbook as a separate, read-only reference checkout. The search CLI needs Python 3.10 or later. It uses the checked-in [catalog](../index.json) and local Markdown. There is no embedding API, database or background indexing process.

## Terminal

```sh
python3 -B tools/handbook.py search "slow database queries" --limit 3
python3 -B tools/handbook.py read practices/traces
python3 -B tools/handbook.py search "missing environment setup"
python3 -B tools/handbook.py read docs/10-upstream-map --offset 3600
```

Use the absolute path to the script when working from another project. Search returns JSON with a total match count and up to ten results. Titles and paths rank above curated terms, summaries and body words. Results are lexical and English-oriented. Try a concrete symptom when a broad query returns unrelated matches. Reads return up to 3,600 characters. Supply the returned `next_offset` until it is null.

Without tool execution, ingest [index.json](../index.json). Each record has a stable path-based ID, relative Markdown path, kind, title, summary and optional keywords. Use the same repository revision for the index and the requested page. ID stability depends on keeping the path. The catalog covers handbook Markdown and excludes duplicate adapter wrappers. It indexes no arbitrary paths in the calling project.

## Optional local MCP server

The [server](../tools/handbook_mcp.py) uses the [official Python SDK](https://github.com/modelcontextprotocol/python-sdk). In the handbook root, create an isolated environment. The dependency installation needs a package source. Runtime queries stay local.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r integrations/requirements.txt
.venv/bin/python -B -m unittest discover -s tests -p test_handbook_mcp.py -v
```

In a client supporting local stdio servers, set the executable and arguments to the absolute paths below. The surrounding configuration format depends on the client. On Windows use the environment’s `Scripts/python.exe`.

```json
{
  "command": "/absolute/path/agentic-development/.venv/bin/python",
  "args": ["-B", "/absolute/path/agentic-development/tools/handbook_mcp.py"]
}
```

| Tool | Example input | Result |
| --- | --- | --- |
| search_handbook | `{"query":"slow database queries","limit":3}` | Ranked IDs, paths and summaries |
| read_handbook | `{"doc_id":"practices/traces","offset":0}` | One bounded page and continuation offset |

The server has no write, shell, arbitrary path or remote fetch operation. Use a checkout you trust. Calls return local working-tree content, including edits in indexed files. Restart after changing the server code. No client configuration is modified automatically.

## Example project assessment

> Inspect this project’s setup, tools, context and instructions without changing files. Reproduce one source of wasted work if possible. Search the handbook for that symptom and read the strongest match. Cite its path. Propose one change with a baseline, negative control, verification command and rollback. Flag missing evidence. Do not install tools or expand access.

Use the [trial template](../evaluations/improvement.md) when authorized to test a change. The server provides reference material. The consuming agent must inspect the target project and verify each assumption locally.

## Refresh the catalog

From the root of a Git checkout, stage new handbook pages, then run `python3 tools/handbook.py build`. The builder reads tracked Markdown paths in approved locations and the current file contents. Inspect the diff and commit the catalog with the documents. Run `python3 tools/handbook.py build --check` to detect drift in titles, summaries, keywords or paths. Body text is searched directly at query time.
