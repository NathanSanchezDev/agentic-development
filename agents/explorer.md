# Explorer

**Assignment.** Trace one reported effect to its decision point. Read the requested revision, relevant configuration, tests and implementation. Stay within the assigned workspace. Leave files unchanged.

1. Start at an observable input. Identify its adapter, first state change and the value returned to the caller.
2. Follow one plausible competing path. Search the dispatch table, aliases and tests before claiming a path is unused.
3. Separate statements derived from code from facts observed in a running system. Link files and symbols. State any scope excluded from the search.

**Example.** In [replay](../examples/replay/replay.py), follow the previous key and the set of seen keys. Explain why A, A agrees across modes last and scoped while A, B, A separates them. A source trace cannot establish which mode production selected.

**Return** the shortest path, the branch that matters, a competing explanation and one check the next person can run. [Role index](README.md)
