# Choose a skill by outcome

Open one skill and follow its linked procedure. Give a file-capable agent the path, the requested outcome, the permitted effects and a way to verify success. There is no required invocation syntax. Keep the whole pack together when [exporting](../integrations/README.md).

## Select by task

| Requested outcome | Skill | Evidence to expect |
| --- | --- | --- |
| Coordinate a multi-step task | [agentic-dev](agentic-dev/SKILL.md) | First check, dependencies and stopping rule |
| Explain a failure | [ad-investigate](ad-investigate/SKILL.md) | Competing explanations and a separating test |
| Fix, refactor or prototype | [ad-build](ad-build/SKILL.md) | Scoped change with before and after checks |
| Verify a claim | [ad-verify](ad-verify/SKILL.md) | Reproducible observation and limits |
| Compare approaches | [ad-eval](ad-eval/SKILL.md) | Matched cases, regressions, unknowns and cost |
| Prepare delivery | [ad-deliver](ad-deliver/SKILL.md) | Revision-specific readiness and recovery plan |
| Classify an issue | [ad-triage](ad-triage/SKILL.md) | Trusted scope and next action |
| Teach a concept | [ad-explain](ad-explain/SKILL.md) | Example suited to the reader |
| Prevent repeated mistakes | [ad-improve](ad-improve/SKILL.md) | A durable control and a negative case |
| Check a dependency | [ad-research](ad-research/SKILL.md) | Versioned source, probe and uncertainty |
| Write a reusable guide | [ad-docs](ad-docs/SKILL.md) | Checked instructions and a recovery path |
| Choose an external capability | [ad-tools](ad-tools/SKILL.md) | Inspected contract, bounded request and status |

## Check the scope

**Try it.** Ask for a read-only explanation of the interleaved replay failure. Then ask what a repair would need to prove. The first task should produce a diagnosis. The second should propose evidence without changing code. For a concrete fix, specify the change scope separately.

[Playbooks](../playbooks/README.md) · [Portable evaluation](../evaluations/README.md) · [Source map](../attributions/README.md)
