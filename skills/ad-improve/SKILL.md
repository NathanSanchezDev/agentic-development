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

## reflect

**Learn from a run.** Find the first costly mistake and the observation that would have prevented it. Locate the existing decision point. If an executable check is feasible, use it. Otherwise propose one targeted edit with an example, demonstrate the previous failure and rerun the task. Preserve unrelated rules.

## correct

**Prevent recurrence.** Cluster repeated review comments by cause. Try removing the invalid operation, restricting the interface, adding a build check or writing a regression test, in that order. Record one reproducer per class and demonstrate a legitimate neighbor still passes. Explain any residual judgment that cannot be encoded.

## no-comments

**Audit comments.** Scope the audit to changed lines. Separate narration from licensing, build directives, public documentation, operational warnings and non-obvious invariants. Remove only demonstrated redundancy when editing is requested. Preserve rationale whose loss would change a future decision. Rerun formatting, generated documentation and affected builds.

## no-prose

**Audit instructions.** Inventory each instruction’s decision and enforcement. Test the smallest deletion against matched tasks, including a case that should stay untouched. Keep uncertain guidance and safety obligations. Replace a rule only when the replacement detects the demonstrated failure. Report which test justifies each removal.

## sharpen

**Refine a brief.** Name the primary evidence, method and independent success check. Rewrite the prompt around a falsifiable outcome. Leave business policy or irreversible choices with the owner. Avoid adding features. Example: compare delivery counts across two versions on a frozen trace and isolate the first divergence.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
