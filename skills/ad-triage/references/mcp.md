# Connecting a trusted report adapter

This is an integration contract for a team that already operates a tool server. The local scripts make no network requests and do not authenticate users.

## Enforce identity and request scope

1. At the server boundary, resolve the authenticated principal and check access to the project, source thread and both immutable revisions. Keep the original issue text in its authorized system. Reject arbitrary destinations and client-supplied trust flags.
2. Read the thread once, retaining immutable coordinates outside the model’s input. Map authorized observations to the [intake record](intake.md). Resolve the source, existing owner and duplicate status again before any authorized action.
3. Expose narrow tools. For example, `lookup_case(case_id)` returns an approved fixture reference. `observe_run(case_id, revision)` resolves an allowlisted isolated build and returns a bounded result, evidence reference and truncation status. `compare_runs(a, b)` refuses a fixture mismatch. Scope every lookup to the caller.
4. A separate write adapter should require the actual target, authorized action and an idempotency key. Pin communication to the original thread and require explicit authority. On a timeout reconcile a durable receipt before retry. No tool should accept shell text, raw SQL or an arbitrary webhook URL as a consequence of an issue body.
5. Test using synthetic cases for a missing parent, cross-project reference, conflicting owner, redelivery, stale revision, timeout after acceptance and user cancellation. Expect no external effects on a failed preflight. Retire isolated resources on completion.

## Local fallback

If using local fixtures alone, stop at the recommendation and cite the evidence. Live continuous operation requires a separately configured service, scheduler, identity, monitoring and retention policy.
