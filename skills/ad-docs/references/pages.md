# Pick the right page

| Reader’s task | Include | Acceptance check |
| --- | --- | --- |
| Learn a concept | One example, a prediction and a counterexample | Reader can explain why the counterexample fails |
| Complete a task | Requirements, ordered steps, success signal and recovery | A fresh checkout reaches the stated result |
| Look up an interface | Parameter types, defaults, constraints, effects and errors | Representative requests agree with the implementation |
| Diagnose a symptom | Failing observation, discriminating check and next action | Both broken and healthy controls follow the intended path |

## Example troubleshooting entry

**A repeated shipment still reduces stock.** Run `python3 examples/replay/replay.py compare` from a checkout of the handbook. Inspect the adjacent and interleaved rows. If the last-ID consumer passes the first and fails the second, check whether a different shipment replaced the remembered key. If both fail, inspect the duplicate check before changing its storage strategy.

**Recovery check.** The scoped column should pass both rows. That verifies this fixture only. A restart test needs persistent state. If the example directory is absent in an installed skill pack, obtain the example from the original checkout or substitute an equivalent fixture.
