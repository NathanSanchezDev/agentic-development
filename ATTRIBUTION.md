# Credit and licensing

**Lauren Tan ([@poteto](https://github.com/poteto)) created [pstack](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack).** Her work on runtime verification, agent evaluation and engineering constraints inspired this repository. Her [talk](https://www.youtube.com/watch?v=XALMxKMRFS8) is the primary source for [the original guide](docs/08-sources.md).

The original skills and playbooks adapt pstack 0.15.51 at [cursor/plugins commit 200f83121db39557df1aaed3bd11738d6b4f2eff](https://github.com/cursor/plugins/commit/200f83121db39557df1aaed3bd11738d6b4f2eff). The original [MIT license](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/LICENSE) and copyright notice are preserved [inside the pack](skills/agentic-dev/LICENSE.pstack). Keep the notice with redistributed adaptations.

This is an independent adaptation maintained in Nathan Sanchez’s agentic-development repository. It is not an official Cursor, OpenAI or Lauren Tan release. The upstream license applies to the upstream material. This notice does not assign a new license to unrelated project content.

## What changed

- The [coverage map](docs/10-upstream-map.md) links all 60 core definitions, the three Benny automation skills and 22 playbooks to their original files and local equivalents. It covers pstack at this revision, excluding unrelated Cursor plugins and duplicate harness distributions.
- Nine portable skills replace the original command surface. The 24 engineering principles live in a shared decision guide. Playbooks load on demand.
- The procedures favor the current runtime and project checks. Fixed model names, private application controls, implicit cloud scheduling and blanket comment removal are omitted. The local tools evaluate supplied data without contacting GitHub, Slack or model providers.
- The shipment example, executable checks, review scenarios and setup instructions are specific to this adaptation. They use synthetic cases.

## Workflow audit

The [decision audit](docs/13-pstack-audit.md) includes the supporting worker, comment reviewer, monitor, issue intake and statechart contracts. Lauren Tan’s pstack informs the expanded instructions and offline checks. The new Python scripts implement local decisions using supplied observations. The audit identifies differences in host responsibilities and evidence requirements.

## Updating the comparison

Resolve a new immutable cursor/plugins revision. Compare the path inventory under `pstack/skills` and `pstack/automations/benny/skills` for SKILL.md files and `pstack/skills/poteto-mode/playbooks` for Markdown files. Read changed procedures and their dependencies. Review licensing, revise the local decisions and [map](docs/10-upstream-map.md), and rerun the [validation commands](README.md#validation). Avoid updating the revision alone.

## Harness engineering

[Philipp Schmid](https://www.philschmid.de/superhuman-bash) of Google DeepMind presented [*I deleted 90% of my harness (And It Got Better)*](https://www.youtube.com/watch?v=AnUH-wLTizU) at AI Engineer Code Summit 2026. AI Engineer published the [recording and slide notes](https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got). His experiments informed [chapter 12](docs/12-harness-engineering.md) and the harness comparison guidance in [ad-eval](skills/ad-eval/SKILL.md).

The [offline lab](tools/harness_lab.py), its synthetic measurements and the proposed agent trials are original work for this repository. The lecture’s model results belong to Schmid’s experiment.

## Portable edition

The [Schmid source map](attributions/README.md) records the four skill definitions, seven workflows and three roles reviewed in ia-agents, plus the separate self-learning and MCP CLI projects. Three additional skills bring the total to twelve. The new playbooks, role descriptions, scorer and tool catalog were written for this repository. The older pstack adaptations retain their MIT notice. No affiliation or endorsement is implied.

## Engineering field guides

The [eight guides](practices/README.md) credit Mitchell Hashimoto, Matt Pocock, Simon Willison, Jesse Vincent, Scott Cooper, David Cramer, Matt Carey and Alistair Gray. Each links the original account or repository. The local experiments, trace fixture and handbook search implementation were written for this project. The optional MCP adapter imports the [official Python SDK](https://github.com/modelcontextprotocol/python-sdk).
