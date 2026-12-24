# Agentic Development

A practical handbook for building and evaluating software with AI agents. **12 portable skills · 29 playbooks · 3 agent roles**. Use the procedures with a person, a coding assistant or your own runtime.

[Topic index](INDEX.md) · [Glossary](GLOSSARY.md) · [Skills](skills/README.md) · [Playbooks](playbooks/README.md) · [Environments](environments/README.md) · [Agent search](integrations/handbook-search.md) · [Credits](attributions/README.md)

## Explore Lauren Tan’s workflows

The [pstack audit](docs/13-pstack-audit.md) pairs each of 85 source entries with a decision, practice request and grading criterion. Try [handling a stale PR](skills/ad-deliver/references/monitor.md), [detecting a leaked answer](skills/ad-eval/references/trial-audit.md) or [checking an existing fix](skills/ad-triage/references/intake.md#check-an-existing-fix). Search by the original name with `python3 tools/handbook.py search "/poteto-mode" --limit 1`.

## Learn from working engineers

[Eight field guides](practices/README.md) trace how engineers changed their workflows and give you a local exercise for each. Start with [Mitchell Hashimoto on repeated mistakes](practices/feedback.md), [Matt Pocock on domain language](practices/domain.md) or [Scott Cooper on investigating slow queries](practices/traces.md). Use the [trial record](evaluations/improvement.md) to decide whether a practice helps your project.

## Work within a specific environment

Choose a [standalone environment module](environments/README.md) for [restricted organizations](environments/restricted-access.md), [classic .NET builds](environments/framework-build.md), [Prism for WPF](environments/prism-wpf.md), [WinForms](environments/winforms.md), [C# APIs](environments/csharp-api.md) or [internal tooling and MCP](environments/internal-tools.md). Combine only the modules that apply.

[Watch six talks](environments/talks.md) · [Apply Lauren Tan’s practices](environments/lauren-tan.md) · [Run the WinForms lab](examples/winforms-events/README.md) · [Add a new environment](environments/profile.md)

## Give an agent a search tool

Search from this checkout with Python 3.10+. Use the returned `read_id` for the matching section or `id` for the whole document.

```sh
python3 -B tools/handbook.py search "slow database queries" --limit 3
python3 -B tools/handbook.py search "what is MCP" --kind glossary --limit 1
python3 -B tools/handbook.py read "GLOSSARY#model-context-protocol-mcp"
```

For another project, point its agent at the [read-only MCP server](integrations/handbook-search.md) or the [JSON catalog](index.json). [Agent instructions](AGENTS.md) describe how to investigate local problems, test a single change and record a rollback.

## Start with a bug

A customer reports a duplicate shipment. A patch ignores consecutive copies of a message. The test passes, but inventory still drops twice when another shipment arrives between the copies. How would you get an agent to find that mistake?

From the repository root, run the following with Python 3.10 or newer. The shipment labs use synthetic data and the standard library. They need no model, account, database or network connection.

```sh
python3 -B tools/pilot.py
```

Look for `A, B, A` in the first failure. The west warehouse should have seven units. It has five. Across 121 ordered inputs, a consumer that remembers IDs per warehouse fixes 48 failures and preserves 73 passes. That establishes a bounded result for these two programs. To test an agent, use [the behavior trials](docs/11-behavior-trials.md).

## Pick a learning path

| Goal | Start here | Put it to work |
| --- | --- | --- |
| Verify a proposed fix | [Engineering principles](principles/README.md) | [Replay lab and Go example](examples/replay/README.md) |
| Improve an agent’s decisions | [Workflow patterns](patterns/README.md) | [Roles and handoffs](agents/README.md) |
| Build a tool integration | [MCP and tool boundaries](mcp/README.md) | [Discover a tool and inspect its contract](examples/tool-discovery/README.md) |
| Reduce overhead | [Harness design](harness/README.md) | [Compare full and compact responses](docs/12-harness-engineering.md) |
| Decide whether to keep a skill | [Skill authoring](skills/ad-improve/references/authoring-a-skill.md) | [Score enabled and disabled trials](evaluations/README.md) |
| Adopt the pack | [Portable setup](integrations/README.md) | [Optional Codex adapter](docs/09-codex.md) |

## Reading guide

| Chapter | Question it answers |
| --- | --- |
| 01 · [Trust and delegation](docs/01-trust.md) | Which decisions can an agent make on its own? |
| 02 · [Runtime verification](docs/02-verification.md) | What observation would disprove the proposed fix? |
| 03 · [Skills and evaluations](docs/03-evaluations.md) | How can we tell whether an instruction helps? |
| 04 · [Cloud agents and MCP](docs/04-orchestration.md) | How do we turn a report into a reproducible investigation? |
| 05 · [Architecture and CI](docs/05-architecture.md) | Which recurring review comments belong in code? |
| 06 · [Delivery, cost and risk](docs/06-delivery.md) | When does greater autonomy pay for itself? |
| 07 · [Field guide](docs/07-field-guide.md) | What goes in a task, evidence report and rollout plan? |
| 08 · [Video notes and references](docs/08-sources.md) | What did Lauren Tan report, and what remains unproven? |
| 09 · [Optional Codex integration](docs/09-codex.md) | How does the original integration work? |
| 10 · [pstack adaptation map](docs/10-upstream-map.md) | Where did each upstream definition go? |
| 11 · [Behavior trials](docs/11-behavior-trials.md) | How can I assess an agent session? |
| 12 · [Harness engineering](docs/12-harness-engineering.md) | How much does an agent need to read to diagnose a bug? |
| 13 · [pstack workflow audit](docs/13-pstack-audit.md) | What should an agent do at each difficult decision? |

## Validation

```sh
python3 tools/check.py
python3 -B -m unittest discover -s tests -v
(cd examples/replay && go test -v replay_test.go)
```

The last check needs Go. A separate [Windows CI exercise](examples/winforms-events/README.md) builds the classic .NET Framework 4.8 fixture. The optional [MCP round-trip test](integrations/handbook-search.md) needs the Python SDK. In a Git checkout validation checks the search catalog for drift. To use the skills in another checkout, see [export and migration](integrations/README.md). The portable files live in `skills/`. Older scripts referencing `.agents/skills/` need a path update.

## Where the ideas came from

Lauren Tan’s [pstack](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack) and [talk](https://www.youtube.com/watch?v=XALMxKMRFS8&t=339s) inform the verification practices. Philipp Schmid’s [ia-agents](https://github.com/philschmid/ia-agents), [skill evaluation guide](https://www.philschmid.de/testing-skills) and [AI Engineer lecture](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s) inform the workflows, tools and evaluation exercises.

[Research notes](research/README.md) · [Source-by-source decisions](attributions/README.md) · [Credit and licensing](ATTRIBUTION.md)
