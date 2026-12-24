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

**Choose a workflow.** Find the closest outcome in the table above and read that sibling SKILL.md directly. Resolve file paths from its own directory. Read only the matching playbook. For compound work, finish the first check before changing modes. Example: diagnose a retry, implement the demonstrated fix only if requested, then repeat the original replay. A request to inspect a PR ends with findings. It never implies a push.

## poteto-help

**Help.** Identify the requested output, name the narrowest skill, give one runnable prompt and link its file. If someone asks how to ship a stack, explain the evidence and authorization needed and stop. For missing skills, check the folder, frontmatter and working directory before advising a restart.

## setup-pstack

**Capability check.** Identify available tools, test commands, writable areas, budget and owner decisions from this session and repository. Try one cheap read-only check. Use the current model and available tools. Report missing integrations with a local alternative. Keep choices session-local unless asked to persist settings. Never install a plugin or change global model defaults as a side effect.

## figure-it-out

**Unfamiliar work.** Write the observable finish condition, highest-cost uncertainty and smallest experiment that would change your approach. Order work by that uncertainty. After each check, record whether it eliminated an option. If two attempts fail under the same assumption, test the assumption itself. Close with evidence, residual risks and a repeatable recipe.

## swarm

**Independent work.** Map disjoint outputs and dependencies first. Default to sequential slices. When parallel agents are explicitly requested and supported, give each the same immutable base, a separate writable path, private scratch space and a test. Choose coverage or first passing variant up front. Recheck the combined result. Report missing slices and correlated failures. Never claim independent review from one session.

## show-me-your-work

**Decision record.** For an audit request or long experiment, keep one concise record in approved scratch space. Use columns step, revision, choice, competing option, observation, evidence path, outcome. Append reversals as new rows. Link the evidence that exists and mark gaps. Share decisions and results only, excluding private reasoning, credentials and raw transcripts. Check the final summary against the record.

## recall

**Recover context.** Read the supplied checkpoint and current repository state. Follow only authorized, task-relevant links. Reconcile timestamps against current branch, outstanding checks and open decisions. Label outdated assumptions. Return the current objective, last proven result and first unverified action. Do not continue work on a recall-only request.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](LICENSE.pstack)
