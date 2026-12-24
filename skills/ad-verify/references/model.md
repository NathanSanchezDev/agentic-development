# Bounded retry exploration

The [generator and checker](../scripts/explore.py) enumerate all sequences of length zero through the chosen depth over three events. A and B belong to west. A can independently appear in east. Within one warehouse an event ID never changes payload. Every case starts with ten units per warehouse.

For each prefix the oracle recomputes the total using distinct delivery facts. The implementation under test updates a mutable balance incrementally. Their different representations help detect a fault in the update logic. Both still depend on the agreed identity contract.

## Generate and check the corpus

Run from this repository root in Bash. Change `scoped` to `last` to expose a counterexample. Adapt the middle command to a real implementation in another project.

```bash
set -o pipefail
model=skills/ad-verify/scripts/explore.py
python3 "$model" generate --depth 4 |
  python3 examples/replay/stream.py scoped |
  python3 "$model" check --depth 4
```

## Interpret the result

The adapter reads one JSON object per line with name, start and events. It returns name and history in input order. History contains a complete stock object after every event. Depth 4 gives 121 ordered cases. The checker reports the shortest failing prefix by length. Exit 0 means all histories match, 1 means a mismatch, 2 means malformed or incomplete observations. Depth is limited to 1 through 7.

This finite check does not explore interleavings inside a delivery. To model a database race, separate read, claim, commit, crash and acknowledge into distinct actions. Link atomic transitions to real storage guarantees. Validate a counterexample using two workers before changing service behavior.


## Read a failing prefix

Run the pipeline above with the last-ID consumer. For west starting at ten, decode the first failing prefix as follows. Preserve the remembered ID in a separate column because the same stock value can have different successors.

| Step | Event | Last ID remembered | Expected west | Observed west |
| --- | --- | --- | --- | --- |
| 0 | Start | None | 10 | 10 |
| 1 | A removes two | A | 8 | 8 |
| 2 | B removes one | B | 7 | 7 |
| 3 | A returns | A | 7 | 5 |

The oracle retains both IDs. The running consumer forgets A when B arrives. Repeat with the scoped consumer and the same bound. A pass excludes that discrepancy in these histories only. If the distinction depends on an unseen variable, add it to the projection before drawing conclusions.

Adapted from [Lauren Tan’s statechart workflow](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/statechart/SKILL.md). [MIT notice](../../agentic-dev/LICENSE.pstack)
