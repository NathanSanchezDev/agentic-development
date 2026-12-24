# Investigate a behavior

[ad-investigate](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/investigation.md)

## Frame

Start with a question narrow enough to falsify. For duplicate shipments, ask whether the retry enters the handler twice or a single invocation writes twice. Record the relevant build and the initial condition.

## Inspect

Trace one input through the public boundary to its first effect. Look for a second entry point, asynchronous continuation or generated caller. If the question is about motivation, switch to historical records.

## Act

Test a rival explanation using a read-only observation or an isolated replay. Show the first different value in both accounts. If you cannot reproduce, cite static evidence and leave runtime behavior open.

## Choose the form of the answer

For a walkthrough, start with a one-sentence model. Walk one input through the owners and link the code at the decision, failure and readback. For a recommendation, compare alternatives by the same constraints and name a fact that would change the choice. Include the strongest contrary observation. If asked about motivation, look up [the decision history](../SKILL.md#why).

A dashboard can disable its retry button while the reconciler still writes. Inspect both call paths and the transaction boundary before recommending where deduplication belongs. If one writer is external, mark its behavior unknown and give the smallest trace needed to settle it. Return the finding and possible follow-up separately.

## Finish

Separate facts, inference and unknowns. Finish with the most informative next observation and file or commit references. No product edits or PRs.
