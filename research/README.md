# Research notes

Use the source to form a question. Use the local exercise to find out what evidence would answer it. Dates below refer to publication of the videos.

## Two starting points

| Source | Engineering question | Apply it here |
| --- | --- | --- |
| Lauren Tan, [Agentic AI, December 3, 2026](https://www.youtube.com/watch?v=XALMxKMRFS8&t=339s) | What observation would let an agent catch its own mistake? | [Timestamped notes](../docs/08-sources.md) and [runtime verification](../docs/02-verification.md) |
| Philipp Schmid, [AI Engineer, December 7, 2026](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s) | What does it cost to reach that observation? | [Harness experiment](../docs/12-harness-engineering.md) and [tool catalog](../examples/tool-discovery/README.md) |

## Applying Schmid’s writing

**Design a skill around a decision.** [Writing skills](https://www.philschmid.de/agent-skills-tips) and [project instructions](https://www.philschmid.de/writing-good-agents) raise a placement question. A build command needed on every change belongs in project setup. Diagnosing an incomplete event stream needs a scoped procedure. The invariant that a missing snapshot invalidates a run belongs in code. Try the [research probe](../skills/ad-research/references/evidence.md).

**Test the absence of the skill.** Use [the evaluation guide](https://www.philschmid.de/testing-skills) to design a baseline. A high pass rate with a skill loaded leaves its contribution unknown. Our [scorer](../evaluations/README.md) compares disabled and enabled runs, tests unwanted activation and accounts for missing pairs. The included sample checks the scorer only.

**Check what survives follow-up work.** [Multi-round evaluation](https://www.philschmid.de/evocode-bench) suggests a harder question than passing one prompt. After adding duplicate handling, introduce a second warehouse with overlapping IDs. Preserve earlier cases, then check the new requirement. Report the first regression and distinguish an old failure from a newly introduced one.

**Separate composition from authorization.** [Code mode](https://www.philschmid.de/code-mode) and [MCP design](https://www.philschmid.de/use-mcp-servers) motivate doing predictable transformations near the data. An agent could group hundreds of authorized records locally and return three examples. The [service contract](../mcp/README.md) still needs to reject a cross-project request before returning data.

**Revisit the harness after an upgrade.** Read [the harness essay](https://www.philschmid.de/agent-harness-2026) and [the Bash experiment](https://www.philschmid.de/superhuman-bash). Compare the new model on an unchanged workload first. Then vary tool selection or output size in a separate trial. Without that separation, the reason for an improvement stays unclear.

## Contributing a source

Include an author, direct source, publication date or revision, the claim in your own words, assumptions, counterexample and a local check. Cite the original experiment separately from your measurements. [Source inventory](../attributions/README.md)

## Engineering field studies

[Eight engineers and their practices](../practices/README.md) cover setup, vocabulary, reproducible demonstrations, review, trace analysis, tool design, discovery and CI. Test one change with the [trial record](../evaluations/improvement.md).

## Legacy and restricted environments

The [recording guide](../environments/talks.md) covers six talks about legacy .NET, self-hosted assistants, desktop frameworks, MCP and characterization tests. Compare them with [Tan’s practices by environment](../environments/lauren-tan.md).
