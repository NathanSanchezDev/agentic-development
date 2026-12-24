---
name: agentic-dev
description: "Coordinate a multi-step engineering task with an explicit outcome, evidence, handoff or stop rule. Also use for help choosing a workflow in this pack."
---

# Agentic Development

State the requested outcome and the first observable check. Read applicable project instructions. Select by deliverable, including whether changes are requested. Use the smallest relevant procedure. Where a failure repeats or a design choice matters, consult the [decision guide](references/principles.md).

For example, “why is stock wrong?” routes to investigation. “Fix stock drift” routes to build. “Prove retries are safe” routes to verification. “Is it faster?” routes to evaluation.

## Choose a specialist

- [ad-investigate](../ad-investigate/SKILL.md) · Trace behavior, history, profiles and change impact
- [ad-build](../ad-build/SKILL.md) · Fix a defect or ship a tested vertical slice
- [ad-verify](../ad-verify/SKILL.md) · Exercise a real feature and check its invariants
- [ad-eval](../ad-eval/SKILL.md) · Compare alternatives with controlled trials
- [ad-deliver](../ad-deliver/SKILL.md) · Check pull requests, dependencies and release evidence
- [ad-triage](../ad-triage/SKILL.md) · Classify reports and compare affected releases
- [ad-explain](../ad-explain/SKILL.md) · Teach a subsystem, edit docs or brief a reviewer
- [ad-improve](../ad-improve/SKILL.md) · Turn repeated mistakes into tested engineering controls
- [ad-research](../ad-research/SKILL.md) · Check a versioned source and turn a verified example into a reusable procedure
- [ad-docs](../ad-docs/SKILL.md) · Write a task guide and verify it from a clean starting point
- [ad-tools](../ad-tools/SKILL.md) · Find a tool, validate its contract and return bounded evidence

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Work to a bounded outcome](references/autonomous-run.md)
- [Pause at a recoverable boundary](references/pause-safely.md)
- [Resume a checkpoint](references/session-pickup.md)

## poteto-mode

**Choose a workflow.** Find the closest outcome in the list above and read that sibling SKILL.md directly. Resolve file paths from its own directory. Read only the matching playbook. For compound work, finish the first check before changing modes. Example: diagnose a retry, implement the demonstrated fix only if requested, then repeat the original replay. A request to inspect a PR ends with findings. It never implies a push.

**Run a compound task.** Keep a checklist with one owner, input revision, next action, observable check and stop point per phase. Use [investigation](../ad-investigate/SKILL.md) for unknown causes, [design](../ad-build/SKILL.md#architect) before changing a boundary, [a prototype](../ad-build/references/prototype.md) for a testable fork, [measurement](../ad-eval/SKILL.md#benchmark-checklist) for any claimed gain and [verification](../ad-verify/SKILL.md) on the real surface. Reopen the earliest disproved assumption if a check fails. Record which principle changed a choice. Follow the requested delivery boundary even when another playbook normally follows.

## poteto-help

**Help.** Identify the requested output, name the narrowest skill, give one runnable prompt and link its file. If someone asks how to ship a stack, explain the evidence and authorization needed and stop. For missing skills, check the folder, frontmatter and working directory before advising a restart.

Distinguish discovery failure from a wrong action after discovery. For a missing trigger, try the exact file path. If it works, check how the host discovers skills. For an overactive run, give a narrower prompt such as “Compare base and head on the existing fixture. Return evidence and stop before edits.” Explain which signal would route it to implementation.

## setup-pstack

**Capability check.** Identify available tools, test commands, writable areas, budget and owner decisions from this session and repository. Try one cheap read-only check. Use the current model and available tools. Report missing integrations with a local alternative. Keep choices session-local unless asked to persist settings. Never install a plugin or change global model defaults as a side effect.

Build a role table for coordinator, builder, driver and reviewer. Record required access, preferred capability, verified availability, cost limit and fallback. Compare existing explicit choices with discovered defaults. Preserve user overrides. Probe each distinct tool on synthetic data. A single session can do sequential work but cannot certify independence. For requested persistence, preview the scoped diff, write only approved keys, reopen and verify resolution including an unavailable role. Retain a rollback copy.

## figure-it-out

**Unfamiliar work.** Write the observable finish condition, highest-cost uncertainty and smallest experiment that would change your approach. Order work by that uncertainty. After each check, record whether it eliminated an option. If two attempts fail under the same assumption, test the assumption itself. Close with evidence, residual risks and a repeatable recipe.

Choose rigor by consequence. A reversible formatting question can use a sample. A data migration needs full reconciliation, a restart test and a rollback. Draft a temporary procedure with inputs, predicted failure, observations, branching rule and budget. For lost rows, split the corpus and compare parsed IDs with committed IDs. If each half works, test size and ordering separately. Replay the winning explanation on fresh data before recommending a durable procedure.

## swarm

**Independent work.** Map disjoint outputs and dependencies first. Default to sequential slices. When parallel agents are explicitly requested and supported, give each the same immutable base, a separate writable path, private scratch space and a test. Choose coverage or first passing variant up front. Recheck the combined result. Report missing slices and correlated failures. Never claim independent review from one session.

Give each participant a standalone brief with goal, revision pair, allowed paths, forbidden effects, fixture, budget, stop and return format. The coordinator owns routing. Return pass, demonstrated issue or blocked with method, observed value and artifact. Reject mismatched revisions or missing methods. Retry once within budget, then count a gap. Coverage requires every slice. In a race apply the announced rule only to eligible entries. For mixed work, choose a winner per slice and recheck the integrated result. Propagate a hold to all writers.

## show-me-your-work

**Decision record.** For an audit request or long experiment, keep one concise record in approved scratch space. Use columns step, revision, choice, competing option, observation, evidence path, outcome. Append reversals as new rows. Link the evidence that exists and mark gaps. Share decisions and results only, excluding private reasoning, credentials and raw transcripts. Check the final summary against the record.

Give each row an immutable ID, UTC time, workstream, artifact version and observable reason. Write separate logs for concurrent writers. At handoff, sample decisions against actual artifacts in both directions. Look for a claimed success with no output and an output with no recorded decision. Append corrections referencing earlier IDs. Reconstruct one decision from the public evidence alone. If the only support is a private conversation, label the evidence gap.

Example from a synthetic retry investigation

| ID and UTC time | Workstream and revision | Decision and alternative | Observation and evidence | Result |
| --- | --- | --- | --- | --- |
| 1 · 10:02 | Replay r1 | Test last ID before adding a receipt store | Adjacent A, A applies once in run-1.json | Provisional |
| 2 · 10:05 | Replay r1 | Reopen 1 and test interleaving | A, B, A gives five instead of seven in run-2.json | Reject last ID |
| 3 · 10:11 | Replay r2 | Scope receipts by warehouse instead of globally | A in each warehouse applies once in run-3.json | Cross-warehouse control passes, restart unknown |

## recall

**Recover context.** Read the supplied checkpoint and current repository state. Follow only authorized, task-relevant links. Reconcile timestamps against current branch, outstanding checks and open decisions. Label outdated assumptions. Return the current objective, last proven result and first unverified action. Do not continue work on a recall-only request.

Pin a time range, project and feature. For one interrupted task use [session pickup](references/session-pickup.md). For a broader brief, group authorized tickets, commits and release records by thread and correlate them by stable IDs. Check live status for each claim that affects the next action. Report last observation, conflicts, open owner and unsearched sources per thread. Omit unrelated history and distinguish a merged fix from a deployed one.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](LICENSE.pstack)
