# Separate deterministic checks from agent judgment

Use when unattended tasks stall in repeated CI runs, use unnecessary tools or finish without evidence.

## What changed for Alistair Gray and Stripe

Gray’s [Minions engineering account](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) describes adapting an early [goose](https://github.com/block/goose) fork to unattended engineering tasks. Stripe interleaves scripted steps with agent decisions, provisions isolated development environments, limits the available tool set per task and bounds CI retries. Minions and Toolshed are described internal systems. This is an independent application of the published design.

## Lay out one workflow

| Stage | Owner | Output or stop |
| --- | --- | --- |
| Prepare | Script | Freeze revision and fixture, confirm required runtime and writable scratch path |
| Diagnose | Engineer or agent | Reproduction and smallest conflicting expectation |
| Verify baseline | Script | Broken control fails for the predicted reason, healthy neighbor passes |
| Repair | Authorized implementer | Scoped change with no edits to the independent grader |
| Check | Script | Tests, formatting, changed files and revision-specific evidence |
| Decide | Reviewer | Accept for review, return one concrete failure or stop with evidence |

Give a diagnosis task read access and a replay command. Add editing only for repair. Keep release authority separate. Put fast checks before remote CI. Set a retry budget before running. If a failure repeats without a new observation, send it to an owner with the shortest reproducer.

## Exercise

Run `python3 -B tools/pilot.py`. Identify which of its stages are deterministic. The intake result recommends checking release coverage. Decide what additional evidence would be required before creating a second patch. A green local result establishes nothing about which revision reached users.

**Keep or revert.** Compare time to the first actionable failure, CI attempts per accepted change and false approvals. If attempts fall because the workflow drops failing cases, reject the experiment. Keep the starting manifest and count interrupted work.

[Handoff roles](../agents/README.md) · [Release checks](../skills/ad-deliver/references/shipping.md)
