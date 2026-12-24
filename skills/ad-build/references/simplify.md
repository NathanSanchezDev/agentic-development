# Simplify a changed path

Start with one concrete obstacle for the next reader, such as duplicated validation hiding which error wins. Pin the behavior first with a table of input, output, error, order and side effects.

1. Trace a normal request and a failure. Include empty input, duplicate requests and cancellation when relevant.
2. Restrict the edit to the confusing decision. Name an invariant, remove a redundant branch or separate a pure calculation from I/O. Keep unrelated formatting separate.
3. Compare observations on the original and candidate revisions. Check error precedence, ordering, resource lifetime and the number of external calls. Follow the [refactoring procedure](refactoring.md) for public contracts.
4. Revert only your proposed simplification if it requires a behavior change. Report a separate defect with the failing example.

**Example.** Replacing a warehouse-and-ID key with a single shipment ID looks shorter. The scoped IDs fixture exposes the lost distinction. Reject the change even though adjacent retries still pass.

[Parent skill](../SKILL.md) · Adapted conceptually from [code-simplifier in Philipp Schmid’s ia-agents](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/code-simplifier.md).
