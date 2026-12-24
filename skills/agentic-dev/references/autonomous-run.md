# Work to a bounded outcome

[agentic-dev](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autonomous-run.md)

## Frame

Translate the goal into a check that can fail. Identify allowed edits, side effects, maximum time or iterations and a stop condition. Preserve the current baseline and pre-existing edits.

## Inspect

Attempt one evidence-driven change. Recheck the external result. Retain an attempt only when it advances the predicate without breaking controls. Keep a short record of eliminated hypotheses and the next alternative.

## Act

If nothing changes, inspect the shared assumption and try a different observation. Stop when evidence is unavailable, the budget ends, the owner must decide or the check passes. Do not create schedules or claim background execution from an interactive request.

## Choose a wake condition

For a known event, prefer a supported subscription with an expiry. Otherwise use bounded reads with a delay and an absolute deadline. Without a durable facility, finish the current observation and return a manual resume command. For computation, spend each iteration on one testable hypothesis. Record elapsed cost including waits.

On every wake, check for a hold or cancellation first. Reconcile job identity, current revision and external state with the [decision record](../SKILL.md#show-me-your-work). Ignore duplicate or superseded events. Resume from the last retained change, measure progress and save the next predicate before waiting again. A stalled check calls for a different probe. An unreachable integration calls for a named handoff. Close owned watchers on exit.

## Finish

Report the original predicate, final state, retained and discarded work, evidence and first unresolved step. A budget stop is incomplete even when partial results are useful.
