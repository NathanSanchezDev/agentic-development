# Evaluate an agent procedure

[ad-eval](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/eval.md)

## Frame

Define the changed instruction, task distribution, success predicate, exclusion rule, critical regressions and minimum improvement before generating results. Include a task where the instruction should stay inactive and one where escalation is correct.

## Inspect

Run baseline and variant against identical task, model, budget and repository revision. Use clean workspaces, vary order and keep expected results outside the candidate’s writable scope. Preserve timeouts and tool failures. Track repeats separately.

## Act

Score commands, state and side effects first. For subjective work, hide variant identity and randomize order for an independent reviewer where available. Label self-assessment. Do not convert an ungraded pair into a win.

## Audit what each arm actually saw

Freeze case IDs, repeats, rubric, exclusions, budget and decision threshold outside candidate workspaces. Copy only the allowed revision and assigned treatment into each. Exclude sibling outputs, solution history and scoring files. Use ordinary requests without naming the desired skill. Counterbalance order. Keep case IDs stable and variant identities hidden from graders.

Check permitted tool-access records for treatment reads, control leakage and missing runs. Avoid private conversations. Record unknown exposure when unavailable. Report all assigned outcomes first, then the clean subset with reasons for exclusions. A treatment never loaded is a discovery issue. A leaked answer invalidates that comparison. Keep timeouts in the denominator. Use the [trial audit](trial-audit.md) before interpreting paired wins.

Inspect deterministic failures yourself. For subjective ties, show sanitized pairs in random order to an independent reviewer when available. Resolve disagreement by returning to the original criterion and artifact. If the criterion needs changing, start a new trial. Keep the old result.

## Finish

Compare wins, ties, losses, unknowns and cost on the full set. Inspect each loss. Reject a critical regression. Run a held-out set before recommending promotion. Report sample sizes and the difference between fixture tests and model trials.
