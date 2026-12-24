---
name: ad-improve
description: "Create or revise a repo skill, refine a brief, audit comments or agent guidance, or convert recurring corrections into executable checks."
---

# Improve workflows

Separate a request to recommend changes from permission to edit the target repository. Preserve the user’s preferences and unrelated work. Route new skills to the authoring playbook and use [the evaluation procedure](../ad-eval/references/eval.md) to check changed behavior.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Author a repository skill](references/authoring-a-skill.md)
- [Preserve a lesson from a run](references/session-lesson.md)

## automate-me

**Capture a working style.** Use only examples the user supplied or authorized. Identify repeated preferences, conflicting evidence and one-off decisions. Draft the smallest scope and ask about material ambiguities. Try a matching task and a negative control. Keep personal preferences out of shared defaults and never change global settings incidentally.

Start with existing instructions. Group authorized examples by task type, response style, tool use, verification and delivery. Separate explicit requests from inferred patterns. Preserve counterexamples alongside each proposed default and resolve conflicting scopes using the more specific request. Prefer a patch to the existing personal rule with a rollback. Test routine and exceptional requests separately before saving anything.

## reflect

**Learn from a run.** Find the first costly mistake and the observation that would have prevented it. Locate the existing decision point. If an executable check is feasible, use it. Otherwise propose one targeted edit with an example, demonstrate the previous failure and rerun the task. Preserve unrelated rules.

Reconstruct the input, first wrong decision, missing signal and cost. Ask whether a fresh run with current setup could still make the mistake. If the problem disappeared with stale data, record it locally and stop. Otherwise replay the same task from a clean start with one change. Keep a lesson only when it improves the intended case without harming a nearby task.

## correct

**Prevent recurrence.** Cluster repeated review comments by cause. Try removing the invalid operation, restricting the interface, adding a build check or writing a regression test, in that order. Record one reproducer per class and demonstrate a legitimate neighbor still passes. Explain any residual judgment that cannot be encoded.

Keep a table of failure class, example, responsible boundary, rejected stronger control, chosen enforcement and regression fixture. For a debit before validation, try accepting only a parsed command at the write boundary. Probe each alternate caller and a valid command. If a caller can bypass the check, move enforcement to their shared owner. Retire superseded advice once coverage is demonstrated.

## no-comments

**Audit comments.** Scope the audit to changed lines. Separate narration from licensing, build directives, public documentation, operational warnings and non-obvious invariants. Remove only demonstrated redundancy when editing is requested. Preserve rationale whose loss would change a future decision. Rerun formatting, generated documentation and affected builds.

Make a comment-only proposal and inspect its diff before accepting it. For each suppression, inspect the actual diagnostic. A correctness warning needs a separate fix. For a workaround, verify its external constraint and identify the symbol that would have to change to remove it. Preserve unresolved constraints. Report removed narration, retained exceptions, proposed code fixes and validation separately.

## no-prose

**Audit instructions.** Inventory each instruction’s decision and enforcement. Test the smallest deletion against matched tasks, including a case that should stay untouched. Keep uncertain guidance and safety obligations. Replace a rule only when the replacement detects the demonstrated failure. Report which test justifies each removal.

Classify each line as enforced, mechanically enforceable, judgment or operational obligation. Prove an equivalent check catches the mistake before deleting duplication. For remaining judgment calls, freeze a pruning rule and compare clean anonymous outputs with and without just that line. Include a rare failure and a near miss. Preserve any rule with a regression, missing evidence or an untested safety obligation. Put narrow guidance at the actual decision point.

## sharpen

**Refine a brief.** Name the primary evidence, method and independent success check. Rewrite the prompt around a falsifiable outcome. Leave business policy or irreversible choices with the owner. Avoid adding features. Example: compare delivery counts across two versions on a frozen trace and isolate the first divergence.

Find what an expert would inspect before choosing the intervention. Replace a dashboard average with a representative request trace, the query count and a latency distribution. Specify the test population, competing explanation, acceptable failure rate and freshness check. Preserve any mandated technology. Keep an unmandated cache as one hypothesis.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
