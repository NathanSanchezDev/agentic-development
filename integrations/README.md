# Use the handbook in any environment

The portable pack is a set of linked Markdown procedures, supporting files and standard-library Python checks. It can be read directly. No runner needs to recognize a slash command, configure a plugin or execute a remote action.

## Choose an entry point

| Environment | How to start | What to verify |
| --- | --- | --- |
| Human or chat-only assistant | Read a [playbook](../playbooks/README.md) and supply the relevant inputs | Distinguish a proposed check from an observed result |
| Agent with file access | Give it a skill path and ask it to open the linked references it needs | Confirm it resolved the directory and read the applicable project rules |
| Custom runner | Index names and descriptions from `skills/*/SKILL.md` and load one procedure on selection | Restrict filesystem access, log selection and check tool effects outside the prompt |
| Codex | Use the [optional setup](../docs/09-codex.md) | Verify discovery in a new session |

For example, a prompt usable in Claude Code, Cursor, Gemini CLI or another file-capable host is given below. Native discovery varies. Run the acceptance check in each environment you support.

> Read skills/ad-verify/SKILL.md and its bounded replay reference. From the repository root, run python3 -B tools/pilot.py if local execution is available. Report the shortest failing sequence and the expected and observed west balances. If you cannot run it, label that limitation. Leave files unchanged.

Accept A, B, A with seven expected and five observed and an explicit scope limit. A model that claims to have run unavailable commands fails the trial.

## Export the portable pack

From this checkout, replace the destination with an existing project directory. The first command previews the copy. The second writes it.

```sh
python3 tools/install.py /path/to/project --layout portable
python3 tools/install.py /path/to/project --layout portable --apply
```

The portable layout writes twelve directories under `skills/` without vendor metadata. The skill files use relative links within the pack, so keep the directories together. The copy includes the pstack notice and helper scripts. The handbook’s pilot, fixtures and labs stay in this checkout. Use equivalent project checks or run the examples here.

The installer preserves the historical default of `.agents/skills/` when no layout is supplied. That layout adds the optional UI metadata. Both layouts skip identical directories and reject differing or linked destinations before copying. For upgrades, export to an empty staging project and compare with local edits.

## Migrating an older checkout

The authoritative procedures and four scripts moved from `.agents/skills/` to `skills/`. Update hard-coded script paths, for example `skills/ad-verify/scripts/explore.py`. The old discovery directory in this repository contains small links for compatible hosts. Copying it alone will leave broken references. Existing installed packs remain untouched.

## Limits

Skills describe actions. The host supplies tools and enforces access. A local check cannot establish remote identity, merge rights, deployment success, crash safety or independent review. Live browser verification and hosted automations require their own configured environment. The offline suite exercises files, installation and deterministic fixtures. Use [behavior trials](../docs/11-behavior-trials.md) and [paired evaluations](../evaluations/README.md) to assess a particular model and integration.

## Connect a project to the handbook

Use the [search CLI, JSON catalog or optional stdio MCP server](handbook-search.md) from a separate checkout. The agent can retrieve one practice at a time without installing the skill pack in the target project.
