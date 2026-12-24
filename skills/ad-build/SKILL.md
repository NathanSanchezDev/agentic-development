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

Draw both signatures with example calls and failure returns. Count facts each caller must know and paths that can mutate the same state. Prefer a single operation such as applyDelivery that owns both receipt and decrement when storage supports it. After the first caller works, inspect the second for repeated workarounds. Reopen the boundary if it must reconstruct private state. For a contested choice use [design comparison](../ad-eval/SKILL.md#arena).

## tdd

**Fail first.** Take the expectation from the requirement. Pin one externally visible failing observation and one legitimate neighboring case. Run against the base and inspect the exact failure. A compiler error does not demonstrate a behavioral bug. Keep the expectation fixed while correcting the cause. Rerun targeted and surrounding checks and report missing baseline evidence.

Choose the narrowest test that crosses the failing boundary. Check it fails for the predicted reason on the original revision. If the patch already exists, apply the test alone to an isolated baseline where possible. When no automated check can reach the surface, record the precise build, setup, action, wrong value, expected value, control and reset. Keep the live claim pending until a driver returns both observations. Preserve the regression check separately from the fix.

## typescript-best-practices

**TypeScript boundaries.** Parse unknown JSON at ingress. Model outcomes such as applied, duplicate and rejected with a discriminated union. Narrow exhaustively, including errors. Separate IDs that share a primitive type. Derive API types from an authoritative schema when available. Keep transport details in the adapter. Run the project typecheck and exercise malformed input. Avoid casts that silence an unhandled case.

Use a result union with a literal tag. In the remaining switch branch assign the narrowed value to never so adding a declared case breaks the build until handled. Test a new declared variant with the type checker and an unknown wire tag through the runtime parser. Reject malformed data before effects. Derive callbacks from the owning interface and preserve literal keys with satisfies. Check actual compiler diagnostics before accepting an exception. Preserve cause and user-safe context across async errors.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
