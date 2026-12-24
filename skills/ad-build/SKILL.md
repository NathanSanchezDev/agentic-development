---
name: ad-build
description: "Implement a reproduced bug fix, a feature, a contract-preserving refactor, an experiment or a plan for a staged change. Includes Go service boundaries and TypeScript contracts."
---

# Build

Before editing, read the relevant contract and check the working tree. Keep changes scoped to the user’s task. For a Go service, inspect [Go service checks](references/go.md). A plan or a disposable prototype does not authorize a production implementation.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Fix a reproduced defect](references/bug-fix.md)
- [Build a vertical slice](references/feature.md)
- [Plan a migration](references/multi-phase-plan.md)
- [Preserve a contract](references/refactoring.md)
- [Prototype a decision](references/prototype.md)
- [Simplify a changed path](references/simplify.md)
- [Repair a failing suite](references/repair-loop.md)

## architect

**Choose boundaries.** Trace the request through handlers, service and persistence. Sketch two credible signatures and state owners. Compare the failure and restart paths, who can mutate which data and how an old client behaves. Pick the smallest shape that removes a real ambiguity. For an inventory consumer, compare a process-local set with a durable receipt under concurrent delivery.

## tdd

**Fail first.** Take the expectation from the requirement. Pin one externally visible failing observation and one legitimate neighboring case. Run against the base and inspect the exact failure. A compiler error does not demonstrate a behavioral bug. Keep the expectation fixed while correcting the cause. Rerun targeted and surrounding checks and report missing baseline evidence.

## typescript-best-practices

**TypeScript boundaries.** Parse unknown JSON at ingress. Model outcomes such as applied, duplicate and rejected with a discriminated union. Narrow exhaustively, including errors. Separate IDs that share a primitive type. Derive API types from an authoritative schema when available. Keep transport details in the adapter. Run the project typecheck and exercise malformed input. Avoid casts that silence an unhandled case.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
