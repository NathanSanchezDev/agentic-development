# Engineering decisions

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). Use a matching rule when it changes an implementation or a check.

## principle-attack-the-premise

**Test the assumption.** If two patches lose the same event, check whether the producer ever emitted it before changing the consumer again.

## principle-boundary-discipline

**Parse at ingress.** Decode and validate a delivery once in the adapter. Pass typed identifiers to the service. Test malformed input at ingress and policy at the service.

## principle-build-the-lever

**Automate a repeated check.** Work one example by hand, then run the helper on that known case. Confirm the second run changes nothing. Prefer one deterministic pass over speculative parallel edits.

## principle-encode-lessons-in-structure

**Encode a rule.** Restrict the interface that allowed an invalid write. Demonstrate the former misuse now fails. Leave policy text for decisions that still require judgment.

## principle-exhaust-the-design-space

**Explore real alternatives.** Contrast two state owners, request shapes or interaction patterns on the same failure case. Stop when further variations would not change the decision.

## principle-experience-first

**Observe the consumer.** Measure time to the first selectable row and verify its content. Faster blank rendering cannot satisfy a task about usable data.

## principle-explain-the-number

**Qualify measurements.** Record sample spread, work completed and what result would reverse the recommendation. If a speedup coincides with missing responses, reject it.

## principle-fix-root-causes

**Locate the first error.** Trace the first divergent transition. Determine whether its input is legitimate before adding a guard. Replay the valid neighbor that a broad guard might suppress.

## principle-foundational-thinking

**Start with access patterns.** List readers, writers, keys and frequency. Check what a second worker can observe halfway through a write. Design the smallest shared contract first.

## principle-guard-the-context-window

**Limit context.** Read the affected slice, keep full logs in approved artifacts and carry forward the input revision, invariant, counterexample and next command.

## principle-laziness-protocol

**Centralize decisions.** Compute retry eligibility once and pass the result to consumers. Avoid duplicating policy across the handler, dashboard and job runner.

## principle-make-operations-idempotent

**Reconcile after interruption.** Inspect durable state before retrying. Interrupt before commit, after commit and before acknowledgement. Repeating the same intent must preserve one logical effect.

## principle-migrate-callers-then-delete-legacy-apis

**Retire an interface.** Inventory clients, generated bindings and external version promises. Migrate owned consumers and check old usage. Retain a supported compatibility path until its retirement conditions hold.

## principle-minimize-reader-load

**Reduce hidden dependencies.** Compare the number of owners and hops needed to explain one value. Remove a forwarding layer only if doing so preserves a meaningful boundary.

## principle-model-the-domain

**Represent valid states.** Represent accepted, duplicate and rejected as separate outcomes. Enumerate transitions and check the impossible combination of applied and rejected.

## principle-never-block-on-the-human

**Advance independent work.** Prepare fixtures and analysis while a policy decision is pending. Stop only the dependent operation. Never treat waiting time or a workflow name as authorization.

## principle-outcome-oriented-execution

**Verify the final state.** Keep temporary incompatible work isolated. Before exposing the change, verify callers, mixed versions, recovery and the target behavior on the integrated revision.

## principle-prove-it-works

**Observe the result.** Read back the state an actual caller sees. Confirm the verifier fails when a deliberate defect is present in a scratch copy.

## principle-redesign-from-first-principles

**Reconsider the design.** Sketch the design with retries present from day one. Compare it with a local fix on compatibility, migration cost and recovery. Deliver only the justified slice.

## principle-separate-before-serializing-shared-state

**Isolate writers.** Give each worker its own output and combine immutable results. For a genuinely shared balance, choose a transaction or revision check and test a collision.

## principle-sequence-verifiable-units

**Choose checkpoints.** Freeze the fixture before changing behavior. Run the same comparison after each slice. Stop at the first unexpected difference to keep the responsible change identifiable.

## principle-subtract-before-you-add

**Remove needless paths.** Check whether deleting a second retry path would solve the duplication. Confirm the remaining path handles real failures before removing the fallback.

## principle-test-behavior-not-implementation

**Test the contract.** Change the implementation shape and preserve the assertion. Then break the observable outcome in a disposable variant and verify that the same assertion fails.

## principle-type-system-discipline

**Separate identities.** Use distinct named Go types or TypeScript brands for warehouse and event IDs. Parse at the edge and test a swapped-field input separately from internal type checking.
