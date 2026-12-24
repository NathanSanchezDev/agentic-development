# Agentic development

**Nine Codex skills, 22 engineering playbooks and a hands-on guide to verifying agent work.**

[Get started in Codex](docs/09-codex.md) · [Browse the skills](.agents/skills/agentic-dev/SKILL.md) · [Compare with pstack](docs/10-upstream-map.md) · [Credits](ATTRIBUTION.md)

Adapted from [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack). This independent Codex implementation includes [her original MIT notice](.agents/skills/agentic-dev/LICENSE.pstack).

[Measure harness overhead](docs/12-harness-engineering.md) with a second lecture and an offline experiment. Can you diagnose a duplicate shipment from 241 bytes of evidence?

## Try it in Codex

Open this checkout in Codex and ask the following.

> $agentic-dev Investigate the duplicate shipment in examples/replay. Run the pilot, identify the shortest failing sequence and explain which property is still untested. Leave the code unchanged.

Or run `python3 tools/pilot.py` from the repository root. Python 3.10+ is enough. The pilot compares two consumers across 121 ordered inputs, scores the differences and recommends a triage action. It runs offline.

## The problem

A customer reports that a single shipment reduced inventory twice. An agent adds a check for consecutive duplicate messages. Its new test passes. The patch still loses stock when *another shipment arrives between the two copies*.

That gap is the subject of this guide. It follows one bug from a vague report through reproduction, evaluation, architectural checks, review and release. The running example uses synthetic data. You can try it locally without an AI account, database or network connection.

[Start reading](docs/01-trust.md) · [Run the replay lab](examples/replay/README.md) · [Use the review template](docs/07-field-guide.md) · [Jump to the video notes](docs/08-sources.md)

## Reading guide

| Chapter | Question it answers |
| --- | --- |
| 01 · [Trust and delegation](docs/01-trust.md) | Which decisions can an agent make on its own? |
| 02 · [Runtime verification](docs/02-verification.md) | What observation would disprove the proposed fix? |
| 03 · [Skills and evaluations](docs/03-evaluations.md) | How can we tell whether a new instruction actually helps? |
| 04 · [Cloud agents and MCP](docs/04-orchestration.md) | How do we turn an incoming report into a reproducible investigation? |
| 05 · [Architecture and CI](docs/05-architecture.md) | Which recurring review comments belong in code? |
| 06 · [Delivery, cost and risk](docs/06-delivery.md) | When does greater autonomy pay for itself? |
| 07 · [Field guide](docs/07-field-guide.md) | What should go in the task, evidence report and rollout plan? |
| 08 · [Video notes and references](docs/08-sources.md) | What did Tan actually report, and what remains unproven? |
| 09 · [Codex setup and examples](docs/09-codex.md) | How do I run the skills here or copy them into another repository? |
| 10 · [Upstream adaptation map](docs/10-upstream-map.md) | Where did each skill, principle and playbook go? |
| 11 · [Behavior trials](docs/11-behavior-trials.md) | How can I assess an actual Codex session? |
| 12 · [Harness engineering](docs/12-harness-engineering.md) | How much does an agent need to read to diagnose a bug? |

## Try one experiment

From the repository root, run the following with Python 3.10 or newer.

```sh
python3 examples/replay/replay.py compare
```

The command runs three implementations against the same cases. Look at the row for `interleaved`. Two implementations pass the easy duplicate test. Only one passes the interleaved case. The [lab](examples/replay/README.md) also includes a Go implementation and an exercise that breaks a seemingly reasonable fix.

## Where the ideas came from

The original guide is an independent reading of Lauren Tan’s [*SpaceX AI Engineer Lauren Tan: Part 1*](https://www.youtube.com/watch?v=XALMxKMRFS8), uploaded by Agentic AI on December 3, 2026. The guide draws on the timestamped transcript. The examples, decision tables, measurements and rollout recommendations are original teaching material. They do not describe an employer’s production environment.

The most useful place to start in the recording is [05:39](https://www.youtube.com/watch?v=XALMxKMRFS8&t=339s), where Tan explains what an agent needs to observe for itself.

[Chapter 12](docs/12-harness-engineering.md) builds on Philipp Schmid’s [AI Engineer Code Summit talk](https://www.youtube.com/watch?v=AnUH-wLTizU), published December 7, 2026. Start at [06:18](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s) for the comparison. Run `python3 -B tools/harness_lab.py` to see what a compact tool response preserves in this repository’s replay.
