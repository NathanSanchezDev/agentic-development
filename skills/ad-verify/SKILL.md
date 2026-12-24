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

## maintain-verification-skill

**Refresh a verifier.** Diff routes, selectors, CLI flags and schemas since the map’s recorded revision. Verify reachability with a fresh instance. Classify each entry as current, stale, blocked or a real defect. Edit only proven mapping drift. Preserve the expected behavior and record the last verified revision per path. Keep product fixes separate.

## create-formal-verification-skill

**Bound a property.** Write a falsifiable invariant and map each action, precondition and atomic boundary to a symbol. Choose bounded enumeration for small finite cases or an available model checker for richer interleavings. Record bounds, assumptions, checker version and excluded effects. Include a deliberate broken control. Package the reproducible command as a project skill if requested. A passing sample suite is never a proof of all executions.

## maintain-formal-verification-skill

**Check model drift.** Compare the previous model-to-symbol map with the current diff. Revisit split transactions, retries, changed ordering, bounds and new statuses. Repair stale mappings without weakening the claim. Rerun both the corrected model and broken control. Report stale model, code violation or insufficient coverage separately. Advance the recorded revision only for checks actually run.

## statechart

**Explain a counterexample.** Use the checker’s actual output. Map each state label to observable fields and each transition to the responsible action. Show a minimal failing path or proof dependencies in Mermaid. Mark truncated exploration, unproved obligations and assumptions. Replay a counterexample through the implementation before labeling a product bug. If a prover is unavailable, present the diagram as explanatory only.

## interrogate

**Challenge a patch.** Freeze the proposed diff and base. Probe independent dimensions such as incompatible input, interrupted work, duplicate delivery and stale reads. Run the same probe on both versions. Rank only observed regressions by impact with location, fixture and command. Keep untested suspicions in an uncertainty section. Leave product code unchanged for review-only requests.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
