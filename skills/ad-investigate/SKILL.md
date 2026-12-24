---
name: ad-investigate
description: "Answer code-path, historical rationale, regression impact, runtime diagnosis or captured trace questions without modifying the product."
---

# Investigate

Read-only by default. Route a supplied profile to trace forensics, a running process to runtime forensics and a code or history question to investigation. If evidence conflicts, give the observed contradiction before offering a diagnosis. Use [Go service checks](../ad-build/references/go.md) to choose a Go observation.

## Playbooks

Read the linked procedure for the matching task before executing it.

- [Investigate a behavior](references/investigation.md)
- [Diagnose a running system](references/runtime-forensics.md)
- [Read an existing trace](references/trace-forensics.md)

## how

**Trace execution.** Start at a concrete entry point and follow one representative input. Identify where it changes shape, who owns state, how cancellation propagates and which effect a caller can observe. Trace the failure branch too. Cite the owning file and symbol at each transition. Flag paths selected by feature flags that you could not inspect.

## why

**Recover rationale.** Locate the introducing and subsequent modifying commits with path history, blame or a symbol search. Read the linked PR discussions or decision records if available. Distinguish recorded intent, constraints observed now and your inference. A deleted branch or absent discussion is a gap. Avoid attributing motives from implementation alone.

## blast-radius

**Change impact.** Pin both revisions. Enumerate direct callers, reflected registrations, queue consumers, stored formats, cache keys and deployment ordering. For each affected boundary, name the failure, test it with a legitimate existing consumer and check a counterexample. Prioritize by reach and reversibility. Label missing downstream coverage rather than declaring compatibility.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
