# Prototype a decision

[ad-build](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/prototype.md)

## Frame

Name the choice, the deciding observation and which assumptions can be mocked. Use a scratch directory and synthetic inputs. Keep the production tree untouched unless the user requested a prototype in it.

## Inspect

Build two small alternatives that differ on the contested dimension. For example, compare key lookup with replay scanning on the same event distribution. Match the inputs and external constraints.

## Act

Capture comparable outputs, costs, usability or error cases. Check whether a simplification in the mock favors one option. If the choice depends on preference, show both results without inventing an objective winner.

## Finish

Return the recommendation, evidence, limitations and scratch location. The prototype remains disposable. Production integration requires its own feature checks.
