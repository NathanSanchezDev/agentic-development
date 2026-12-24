# Search the handbook from any project

Use the handbook as a separate, read-only reference checkout. The search CLI needs Python 3.10 or later. It uses the checked-in [catalog](../index.json) and local Markdown. There is no embedding API, database or background indexing process.

## Terminal

```sh
python3 -B tools/handbook.py search "slow database queries" --limit 3
python3 -B tools/handbook.py read practices/traces
python3 -B tools/handbook.py search "Prism WPF" --kind environment --limit 2
python3 -B tools/handbook.py search "what is a baseline" --kind glossary
python3 -B tools/handbook.py read "GLOSSARY#baseline"
python3 -B tools/handbook.py read docs/10-upstream-map --offset 3600
```

Use an absolute path to the script when working from another project. Search returns JSON with a total match count and up to ten hits. Results are lexical and English-oriented. Titles, paths, curated terms, summaries, headings and body words contribute to ranking. The MCP process reuses parsed content between calls and checks file size and modification time to detect edits.

## Select a section

| Field | How to use it |
| --- | --- |
| `id` | Read the whole document from the beginning. Choose this when you need setup, limits or the surrounding argument. |
| `read_id` | Pass this directly to read for the highest-ranked section. It equals `id` when the whole page is the best match. |
| `heading` and `line` | Locate the matching heading in the source. Line numbers start at one. A page-level result points to its title. |
| `path` and `kind` | Cite the source and distinguish a procedure from a learning example. |
| `summary` | Preview the document. Read the actual section to verify what it says. |

Quote identifiers containing `#` in a shell. A section includes its child headings and stops at the next peer or higher-level heading. Reads return up to 3,600 characters. Follow `next_offset` with the same ID until it is null. Offsets start at zero within the requested section or document. Unknown IDs, invalid offsets and unknown kinds return an error.

## Narrow the search

Use `--kind` in the CLI or `kind` in MCP. Omit the filter to search across the handbook. The first result is a suggested starting point. If a term is unfamiliar, look it up in the [glossary](../GLOSSARY.md) before choosing a procedure.

| Kind | What you get |
| --- | --- |
| `glossary` | A term and a linked example. Try `what is idempotency`. |
| `environment` | Constraints and runtime checks for a specific setup |
| `skill` | An entry point selected by the intended outcome |
| `playbook` | A procedure for a specific engineering decision |
| `reference` | Supporting formats, contracts, checklists and templates |
| `practice` | A field study with a local exercise |
| `role` | A bounded assignment and handoff |
| `guide` | Chapters, labs, directories and integration instructions |

Without a shell, browse the [topic index](../INDEX.md) or ingest [index.json](../index.json). Each record includes a path-based ID, kind, summary, an optional keywords field and a list of headings below the title. Combine `id`, a hash sign and the heading’s `anchor` to read a section. Use `path` plus the same fragment to link to it on GitHub. The catalog excludes duplicate integration wrappers and the generated topic index. Use a matching checkout revision. Renaming files or headings changes their identifiers.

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
| search_handbook | `{"query":"slow database queries","kind":"practice","limit":3}` | Ranked IDs, paths and summaries |
| read_handbook | `{"doc_id":"GLOSSARY#baseline","offset":0}` | One bounded page and continuation offset |

The server has no write, shell, arbitrary path or remote fetch operation. Use a checkout you trust. Calls return local working-tree content, including edits in indexed files. Restart after changing the server code. No client configuration is modified automatically.

## Example project assessment

> Inspect this project’s setup, tools, context and instructions without changing files. Reproduce one source of wasted work if possible. Search the handbook for that symptom and read the strongest match. Cite its path. Propose one change with a baseline, negative control, verification command and rollback. Flag missing evidence. Do not install tools or expand access.

Use the [trial template](../evaluations/improvement.md) when authorized to test a change. The server provides reference material. The consuming agent must inspect the target project and verify each assumption locally.

## Refresh the catalog

From the root of a Git checkout, stage new handbook pages, then run `python3 tools/handbook.py build`. The builder reads tracked Markdown paths in approved locations and the current file contents. Inspect the diff and commit both generated files, `INDEX.md` and `index.json`, with the documents. Run `python3 tools/handbook.py build --check` to detect drift in titles, summaries, keywords, headings, line positions or paths. Body text is searched directly at query time.

## Find a pstack procedure by original name

Search for `/poteto-mode`, `/pstack:swarm` or `bug-fix`. Both the CLI and MCP return the local procedure first. These names are lookup keys only. No command executes. For a playbook, read the full page. For a skill or principle, read the selected section and its prerequisites. A mismatched kind filter still excludes the result. The optional `pstack` field in each relevant catalog record maps exact names to read IDs.

For example, `python3 tools/handbook.py search "/pstack:swarm" --limit 1` points to `skills/agentic-dev/SKILL#swarm`. See the [source comparison](../docs/13-pstack-audit.md) for challenge cases. Keep that comparison out of blind trial workspaces.
