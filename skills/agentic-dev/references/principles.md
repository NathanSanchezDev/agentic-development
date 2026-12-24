# Engineering decisions

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). Use a matching rule when it changes an implementation or a check.

## principle-attack-the-premise

**Test the assumption.** If two patches lose the same event, check whether the producer ever emitted it before changing the consumer again.

Write the assumption both attempts share. Compare the distribution of failures by tenant, version and timing. Change one factor while keeping the rest fixed. If failures follow tenant identity across delays, investigate key scope before trying another delay.

## principle-boundary-discipline

**Parse at ingress.** Decode and validate a delivery once in the adapter. Pass typed identifiers to the service. Test malformed input at ingress and policy at the service.

Reject malformed syntax at each transport boundary. Construct a valid quantity through one shared domain operation. Translate its rejection to an exit code or response only in the adapter. New trust boundaries warrant new parsing even inside one process.

## principle-build-the-lever

**Automate a repeated check.** Work one example by hand, then run the helper on that known case. Confirm the second run changes nothing. Prefer one deterministic pass over speculative parallel edits.

Treat a large one-time sweep as a tooling candidate. Freeze an example and a near miss. Preview the proposed edits, record skipped cases and compare with the manual example. Check each batch independently and verify the final pass is empty.

## principle-encode-lessons-in-structure

**Encode a rule.** Restrict the interface that allowed an invalid write. Demonstrate the former misuse now fails. Leave policy text for decisions that still require judgment.

Replay a former mistake against the new boundary and check every supported caller. Remove duplicated advice when the control covers them. If an untyped caller still bypasses the rule, put a check at its ingress or retain a targeted warning with an example.

## principle-exhaust-the-design-space

**Explore real alternatives.** Contrast two state owners, request shapes or interaction patterns on the same failure case. Stop when further variations would not change the decision.

Vary a consequential axis such as confirmation before delete versus undo afterward. Exercise the mistake and recovery in both. A preference can choose between safe variants only after both meet the recovery contract.

## principle-experience-first

**Observe the consumer.** Measure time to the first selectable row and verify its content. Faster blank rendering cannot satisfy a task about usable data.

Start timing at the user action. Replay a slow load, a keyboard path and recovery from a failed request. End on a usable result with preserved input. Remove an optional control if its only effect is to make that path harder.

## principle-explain-the-number

**Qualify measurements.** Record sample spread, work completed and what result would reverse the recommendation. If a speedup coincides with missing responses, reject it.

Write a reversal threshold before the run. Use counters to explain what would prevent another doubling. Vary the suspected limiter alone. If the result does not track it, retract the causal explanation even if the measurement is reproducible.

## principle-fix-root-causes

**Locate the first error.** Trace the first divergent transition. Determine whether its input is legitimate before adding a guard. Replay the valid neighbor that a broad guard might suppress.

Trace the missing value backward to the first violated contract. If absence is valid, exercise the empty state. Otherwise correct the producing operation and verify both the stored record and the rendered row. Remove speculative guards one by one.

## principle-foundational-thinking

**Start with access patterns.** List readers, writers, keys and frequency. Check what a second worker can observe halfway through a write. Design the smallest shared contract first.

Build a thin executable path from input to readback with representative IDs. Exercise two owners on different keys and then on one key. If one can see an impossible intermediate state, split ownership or change the atomic boundary before adding features.

## principle-guard-the-context-window

**Limit context.** Read the affected slice, keep full logs in approved artifacts and carry forward the input revision, invariant, counterexample and next command.

Set a file and observation budget per phase. Reduce evidence near its source, record the query and a stable artifact pointer, then test that a fresh reader can recover the decisive row. Preserve contradictory evidence when compressing.

## principle-laziness-protocol

**Centralize decisions.** Compute retry eligibility once and pass the result to consumers. Avoid duplicating policy across the handler, dashboard and job runner.

Compare removing the extra path with introducing a new owner. Prefer deletion where the same caller-visible contract survives. Keep an explicit boundary where it carries lifecycle, trust or compatibility responsibilities.

## principle-make-operations-idempotent

**Reconcile after interruption.** Inspect durable state before retrying. Interrupt before commit, after commit and before acknowledgement. Repeating the same intent must preserve one logical effect.

Use a stable operation ID. Inspect the destination after an ambiguous response. Reuse a completed result, resume partial work or stop on conflicting content. Reclaim a lock only when ownership and expiry are established. Exercise two simultaneous retries.

## principle-migrate-callers-then-delete-legacy-apis

**Retire an interface.** Inventory clients, generated bindings and external version promises. Migrate owned consumers and check old usage. Retain a supported compatibility path until its retirement conditions hold.

For a closed set migrate the final caller, remove the old entry and run the contract suite together. For external consumers record compatibility owner, telemetry and retirement date. Check generated bindings and restored old data before removal.

## principle-minimize-reader-load

**Reduce hidden dependencies.** Compare the number of owners and hops needed to explain one value. Remove a forwarding layer only if doing so preserves a meaningful boundary.

Ask a reader to predict the result of one concrete call. Count the locations visited and mutable facts required. If the shorter path now depends on initialization order, prefer explicit input or a smaller owner.

## principle-model-the-domain

**Represent valid states.** Represent accepted, duplicate and rejected as separate outcomes. Enumerate transitions and check the impossible combination of applied and rejected.

List legal events for each state and the outcome of repeats. Encode the transition in one owner. Exercise a cancellation racing dispatch. Require one committed result and an explicit response for the loser.

## principle-never-block-on-the-human

**Advance independent work.** Prepare fixtures and analysis while a policy decision is pending. Stop only the dependent operation. Never treat waiting time or a workflow name as authorization.

Record the unresolved choice, the exact dependent action and the latest safe checkpoint. Test both policies against disposable data if useful. On reply, recheck the assumptions that may have changed before applying the decision.

## principle-outcome-oriented-execution

**Verify the final state.** Keep temporary incompatible work isolated. Before exposing the change, verify callers, mixed versions, recovery and the target behavior on the integrated revision.

Define where another consumer can observe the change. Within one isolated edit, a temporary type error can be acceptable. Across published revisions, shared environments or independently deployed clients, require a working compatibility path at each exposed boundary.

## principle-prove-it-works

**Observe the result.** Read back the state an actual caller sees. Confirm the verifier fails when a deliberate defect is present in a scratch copy.

Use a unique fixture value, verify artifact identity and check that a previous run cannot satisfy the assertion. If the deliberately wrong target still passes, repair the observer before diagnosing the product.

## principle-redesign-from-first-principles

**Reconsider the design.** Sketch the design with retries present from day one. Compare it with a local fix on compatibility, migration cost and recovery. Deliver only the justified slice.

Trace every reader and writer of the assumption. Sketch the ideal owner, then list the compatibility and rollback steps needed to reach it. If the full move exceeds scope, deliver a checked seam and name which consumers still depend on the old shape.

## principle-separate-before-serializing-shared-state

**Isolate writers.** Give each worker its own output and combine immutable results. For a genuinely shared balance, choose a transaction or revision check and test a collision.

Force both jobs to read the same old snapshot, then write in reverse order. Verify both facts survive. If they publish independent facts, use one immutable record per writer. If the rule spans both records, enforce it in a shared atomic operation.

## principle-sequence-verifiable-units

**Choose checkpoints.** Freeze the fixture before changing behavior. Run the same comparison after each slice. Stop at the first unexpected difference to keep the responsible change identifiable.

Record the last green input and isolate the failing unit. Check whether the generator or an exceptional input caused the difference. Re-run the corrected unit and a previously green neighbor before resuming the remaining batch.

## principle-subtract-before-you-add

**Remove needless paths.** Check whether deleting a second retry path would solve the duplication. Confirm the remaining path handles real failures before removing the fallback.

Disable one path in an isolated run. Compare normal success, transient failure and exhausted retries. Verify that deadlines and error reporting still hold. Remove the redundant path before designing another mechanism.

## principle-test-behavior-not-implementation

**Test the contract.** Change the implementation shape and preserve the assertion. Then break the observable outcome in a disposable variant and verify that the same assertion fails.

State the observation boundary before writing a test. Replace a private helper without changing behavior, then introduce a duplicate visible effect without changing the helper count. A useful assertion survives the first change and detects the second.

## principle-type-system-discipline

**Separate identities.** Use distinct named Go types or TypeScript brands for warehouse and event IDs. Parse at the edge and test a swapped-field input separately from internal type checking.

Test an invalid wire value and an otherwise well-formed value of the wrong semantic type. Add a new result variant in a disposable copy and verify consumers fail to compile until exhaustive handling is restored.
