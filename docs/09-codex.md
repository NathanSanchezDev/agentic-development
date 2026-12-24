# Using the Codex skills

[Home](../README.md) · [All 85 upstream mappings](10-upstream-map.md) · [Credit to Lauren Tan](../ATTRIBUTION.md)

This pack brings the engineering practices in the guide into a Codex checkout. Pick a specific skill when you know the task. Use `$agentic-dev` when a task crosses workflows. The default path uses one session and the project’s existing tools.

This is an optional integration. The [portable entry point](../skills/README.md) works without Codex. The files under `.agents/skills` in this checkout route to the canonical instructions in `skills/`. Copying the entry points alone would break those paths. Use the installer for another checkout.

## Start here

Clone the repository and open the checkout in Codex. Run the pilot with Python 3.10 or newer. It uses only the standard library.

```sh
git clone https://github.com/NathanSanchezDev/agentic-development.git
cd agentic-development
python3 tools/pilot.py
```

In a new Codex conversation at the repository root, try this read-only investigation.

> $agentic-dev Investigate the interleaved failure in examples/replay. Run the pilot and explain the shortest failing prefix. Identify a case where two strategies agree. Leave the code unchanged.

Look for a specific prediction. The last-ID strategy rejects an adjacent retry. With A, B, A, it accepts the repeated A after B and brings west to five. Seven is correct. The scoped strategy protects both warehouses independently.

The default pilot compares 121 sequences of length zero through four. The scoped strategy fixes 48 failing sequences and retains 73 passes. The final action is a recommendation to check release coverage. It sends nothing. These are results from two deterministic implementations. They provide no estimate of model quality.

## Choose a task

| Invoke | Example request | Result to inspect |
| --- | --- | --- |
| [`$agentic-dev`](../skills/agentic-dev/SKILL.md) | Choose a workflow for a report of duplicate effects and stop after a plan. | Checkable outcome and clear scope |
| [`$ad-investigate`](../skills/ad-investigate/SKILL.md) | Trace where the consumer forgets A. | Cited decision and competing explanation |
| [`$ad-build`](../skills/ad-build/SKILL.md) | Plan a durable receipt migration. Keep current clients working. | Phase checks, compatibility window and recovery |
| [`$ad-verify`](../skills/ad-verify/SKILL.md) | Find the shortest counterexample up to depth five. | Reproducible prefix and explicit model bounds |
| [`$ad-eval`](../skills/ad-eval/SKILL.md) | Compare two procedures on matched tasks. Veto any critical regression. | Wins, losses, unknowns and vetoes |
| [`$ad-deliver`](../skills/ad-deliver/SKILL.md) | Assess a dependent stack without changing GitHub. | First blocked head and downstream impact |
| [`$ad-triage`](../skills/ad-triage/SKILL.md) | Draft a triage result for an old build that fails while main passes. | A release check before proposing a duplicate patch |
| [`$ad-explain`](../skills/ad-explain/SKILL.md) | Explain why the replay cannot prove crash safety. | An example tied to the implementation |
| [`$ad-improve`](../skills/ad-improve/SKILL.md) | Convert a recurring review comment into a failing test. | A broken and a valid control |
| [`$ad-research`](../skills/ad-research/SKILL.md) | Check an API change against a pinned source. | Evidence and a version boundary |
| [`$ad-docs`](../skills/ad-docs/SKILL.md) | Write a runnable first-use guide. | A checked example and a recovery step |
| [`$ad-tools`](../skills/ad-tools/SKILL.md) | Plan a read-only tool call. | A validated request and evidence limits |

The headings within each skill preserve the upstream vocabulary for lookup. They are procedure names, not additional commands. You can ask `$ad-eval` to run the hillclimb playbook or `$ad-verify` to maintain a feature map.

## Use the pack in another repository

From this checkout, preview a copy into an existing project. Substitute its directory. Apply only after reviewing the destinations.

```sh
python3 tools/install.py /path/to/project
python3 tools/install.py /path/to/project --apply
```

The default installer copies all twelve portable skill directories under the target’s `.agents/skills`, including Lauren Tan’s license notice. It skips identical copies and refuses conflicting directories. It does not modify global configuration, launch Codex, commit or push. To upgrade a customized pack, review the differences manually. The pilot and example belong to this repository. They are not needed for discovery in the destination.

Start a new session in the destination project. If the skills are absent, verify the current folder, check the exact SKILL.md paths and look for disabled or duplicate names. See [OpenAI’s skill documentation](https://developers.openai.com/codex/skills/) for discovery and configuration. To remove the pack, review the destination diff and remove only unchanged directories you installed. Keep local edits.

## Local tools

| Input | Procedure | Output |
| --- | --- | --- |
| Ordered event histories | [Bounded explorer](../skills/ad-verify/references/model.md) | First counterexample across a finite corpus |
| Paired outcomes | [Evaluation rules](../skills/ad-eval/references/pairs.md) | Counts and review decision |
| Trusted report metadata | [Local intake](../skills/ad-triage/references/intake.md) | Routing recommendation |
| Current PR observations | [Queue checker](../skills/ad-deliver/references/queue.md) | Stale evidence and blocked dependencies |

For a Go backend, start with [the service checklist](../skills/ad-build/references/go.md) and [feature map](../skills/ad-verify/references/map.md). A worker can use a [trusted MCP adapter](../skills/ad-triage/references/mcp.md) where available. The included helpers require none.

## Validation

```sh
python3 tools/check.py
python3 -B -m unittest discover -s tests -v
python3 tools/pilot.py --depth 5 --benchmark
```

The first command checks skill structure, references, source mappings and local documentation links. The tests exercise failure modes as well as positive cases. The optional benchmark measures a local Python process including interpreter startup, with five identical workloads and output comparisons. It makes no comparative speed claim. Use a Go toolchain for the [Go replay](../examples/replay/README.md). Use [manual behavior trials](11-behavior-trials.md) to evaluate actual Codex responses.

## Limits

- **Runtime access.** A skill is an instruction set. A check can remain blocked if the environment lacks an application, database, profiler, renderer or model checker. A diagram or a finite replay cannot certify an unbounded system.
- **Automation.** The Benny adaptation provides local classification and an integration contract. It does not subscribe to Slack, issue tickets or start persistent jobs. A browser trigger and video recap require appropriate tools and separate setup.
- **Review.** A CLI result cannot establish who produced the inputs. Review independence and permission to merge must come from the actual project and current head. The pack does not override repository policy.
- **Model evaluation.** Offline checks exercise the helpers. To compare models, run matched prompts in clean sessions with held-out tasks and independent scoring. Do not treat pilot wins as model benchmark results.
