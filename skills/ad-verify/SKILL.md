---
name: ad-verify
description: "Create or refresh project verification skills and feature maps, check bounded properties, review a diff for demonstrable failures or compare a UI against a fixed reference."
---

# Verify

Verify against an independent requirement and preserve the expected result. Use [the feature map template](references/map.md) when building a driver. For retry and ordering work try the [bounded event checker](scripts/explore.py) with the [model notes](references/model.md). For parity read the visual playbook.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Check visual equivalence](references/visual-parity.md)
- [Review a change against behavior](references/review-diff.md)

## create-verification-skill

**Create a verifier.** Find the actual launch command, prerequisites and test identity. In an authorized target repository, add a narrowly named verify skill in the project’s skill directory with a SKILL.md and relative feature map. Document a read-only version probe, the user action, expected output, negative control, artifact and teardown. Exercise a clean start and a known failure before handing it over. Never connect a test driver to a live customer target.

Inventory entry points, supported drivers and existing smoke tests. Define a preflight that reads the running version, profile and a stable ready marker. Allocate distinct ports, stores, identities and artifact paths. Create a feature index from user terms to one file per path using the [map](references/map.md). In each file name the initial state, navigation, target, readback, negative control and teardown. Test isolation by writing a sentinel in one disposable instance and checking the other. Otherwise serialize. Exercise cleanup on launch failure too.

## maintain-verification-skill

**Refresh a verifier.** Diff routes, selectors, CLI flags and schemas since the map’s recorded revision. Verify reachability with a fresh instance. Classify each entry as current, stale, blocked or a real defect. Edit only proven mapping drift. Preserve the expected behavior and record the last verified revision per path. Keep product fixes separate.

Compare the index, feature files and discoverable routes as sets. Flag duplicate IDs, orphaned files and missing paths. First annotate source coverage per entry, including feature flags and changed selectors. Then run a separate live pass from reset state for each path. Reconcile counts for both passes. A stable selector with a wrong result is a product finding. Repair proven driver drift separately and rerun. Report verified, corrected, blocked and defective entries with last good revisions. A partial sweep cannot earn a clean verdict.

## create-formal-verification-skill

**Bound a property.** Write a falsifiable invariant and map each action, precondition and atomic boundary to a symbol. Choose bounded enumeration for small finite cases or an available model checker for richer interleavings. Record bounds, assumptions, checker version and excluded effects. Include a deliberate broken control. Package the reproducible command as a project skill if requested. A passing sample suite is never a proof of all executions.

Start from a loss a caller would observe. List state variables, initial conditions, action guards, writes and concurrency assumptions with file and symbol per step. Split every possible interruption unless the implementation supplies a real atomic guarantee. Use a finite explorer for short histories, an interleaving checker for races and a proof assistant for a general theorem when available. Model a deliberately removed guard. Require a concrete failing trace or failed obligation and a reachable success. Save tool version, configuration, rerun command, exclusions and correspondence to production in the generated skill.

## maintain-formal-verification-skill

**Check model drift.** Compare the previous model-to-symbol map with the current diff. Revisit split transactions, retries, changed ordering, bounds and new statuses. Repair stale mappings without weakening the claim. Rerun both the corrected model and broken control. Report stale model, code violation or insufficient coverage separately. Advance the recorded revision only for checks actually run.

Find checks by their entry commands and covered symbols. Run each unchanged, then inspect every relevant diff since its own last verified revision. Compare guards, transitions, state projection, fairness and bounds. Add newly reachable schedules before evaluating the invariant. Replay a witness in an isolated implementation. Preserve any violation as a finding. Distinguish still aligned, corrected mapping, violation and blocked. Keep old evidence on blocked entries and record which changes would require another sync.

## statechart

**Explain a counterexample.** Use the checker’s actual output. Map each state label to observable fields and each transition to the responsible action. Show a minimal failing path or proof dependencies in Mermaid. Mark truncated exploration, unproved obligations and assumptions. Replay a counterexample through the implementation before labeling a product bug. If a prover is unavailable, present the diagram as explanatory only.

For a state model capture checker result, configuration, reachable count, initial states and counterexample steps. Keep full state IDs when projecting labels. Distinguish different states with the same display name. Mark omitted edges and loops, including a liveness cycle when present. For a proof, show theorem, dependencies, assumptions, admitted gaps and checker status separately. A render success says nothing about the theorem. Use the [bounded witness example](references/model.md#read-a-failing-prefix) when a full checker is unavailable.

## interrogate

**Challenge a patch.** Freeze the proposed diff and base. Probe independent dimensions such as incompatible input, interrupted work, duplicate delivery and stale reads. Run the same probe on both versions. Rank only observed regressions by impact with location, fixture and command. Keep untested suspicions in an uncertainty section. Leave product code unchanged for review-only requests.

Restate intended behavior. Assign independent attack angles where supported or run separate probes serially. Require a minimal fixture and predicted observation from each. Reproduce each claim yourself on base and candidate under equal conditions. Preserve the command, short output and user impact for survivors. Count duplicates, inherited problems, invalid setups and disproved claims separately. If the fixture is unavailable, report a blocked check. A vote cannot turn a suspicion into a finding.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
