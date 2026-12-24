# Handbook index

110 indexed pages. Choose a topic below or search by a symptom from the repository root.

```sh
python3 -B tools/handbook.py search "duplicate callbacks" --limit 3
```

[Start here](#start-here) · [Handbook chapters](#handbook-chapters) · [Working environments](#working-environments) · [Engineering field guides](#engineering-field-guides) · [Skills and roles](#skills-and-roles) · [Labs and evaluations](#labs-and-evaluations) · [Patterns and tools](#patterns-and-tools) · [Playbooks](#playbooks) · [Supporting references](#supporting-references) · [Research and credit](#research-and-credit)

Generated from the [machine catalog](index.json). Edit the source pages and rebuild both indexes together.

## Start here

- [Working with Agentic Development](AGENTS.md)
- [Engineering glossary](GLOSSARY.md)
- [Agentic Development](README.md)
- [Search the handbook from any project](integrations/handbook-search.md)

## Handbook chapters

- [01 · Trust and delegation](docs/01-trust.md)
- [02 · Runtime verification](docs/02-verification.md)
- [03 · Skills and evaluations](docs/03-evaluations.md)
- [04 · Cloud agents and MCP](docs/04-orchestration.md)
- [05 · Architecture and CI](docs/05-architecture.md)
- [06 · Delivery, cost and risk](docs/06-delivery.md)
- [07 · Field guide](docs/07-field-guide.md)
- [08 · Lauren Tan video notes and references](docs/08-sources.md)
- [Using the Codex skills](docs/09-codex.md)
- [The pstack adaptation map](docs/10-upstream-map.md)
- [Behavior trials for the portable pack](docs/11-behavior-trials.md)
- [12 · How much does an agent need to read?](docs/12-harness-engineering.md)
- [Auditing the pstack workflows](docs/13-pstack-audit.md)

## Working environments

- [AI-assisted development in legacy and restricted environments](environments/README.md)
- [Preserve an existing client’s C# API contract](environments/csharp-api.md)
- [Reproduce a classic .NET Framework build](environments/framework-build.md)
- [Internal tools and MCP around legacy applications](environments/internal-tools.md)
- [Applying Lauren Tan’s practices under real constraints](environments/lauren-tan.md)
- [Trace navigation and event ownership in Prism for WPF](environments/prism-wpf.md)
- [Write an environment profile](environments/profile.md)
- [Working inside a restricted organization](environments/restricted-access.md)
- [Talks and documentation for legacy development](environments/talks.md)
- [Verify Windows Forms behavior and designer compatibility](environments/winforms.md)

## Engineering field guides

- [Engineering practices in the field](practices/README.md)
- [Give reviewers a reproducible demonstration](practices/demonstration.md)
- [Make a large tool catalog searchable](practices/discovery.md)
- [Establish shared domain terms before implementation](practices/domain.md)
- [Turn recurring agent mistakes into fast feedback](practices/feedback.md)
- [Give a CLI and an MCP server the same core behavior](practices/interfaces.md)
- [Separate deterministic checks from agent judgment](practices/pipeline.md)
- [Separate specification review from code quality review](practices/review.md)
- [Find backend performance work from traces](practices/traces.md)

## Skills and roles

- [Three roles for an investigation](agents/README.md)
- [Browser verifier](agents/browser-verifier.md)
- [Explorer](agents/explorer.md)
- [Reviewer](agents/reviewer.md)
- [Choose a skill by outcome](skills/README.md)
- [Build · ad-build](skills/ad-build/SKILL.md)
- [Deliver · ad-deliver](skills/ad-deliver/SKILL.md)
- [Write documentation someone can check · ad-docs](skills/ad-docs/SKILL.md)
- [Evaluate · ad-eval](skills/ad-eval/SKILL.md)
- [Explain · ad-explain](skills/ad-explain/SKILL.md)
- [Improve workflows · ad-improve](skills/ad-improve/SKILL.md)
- [Investigate · ad-investigate](skills/ad-investigate/SKILL.md)
- [Research a dependency · ad-research](skills/ad-research/SKILL.md)
- [Select and verify a tool · ad-tools](skills/ad-tools/SKILL.md)
- [Triage · ad-triage](skills/ad-triage/SKILL.md)
- [Verify · ad-verify](skills/ad-verify/SKILL.md)
- [Agentic Development · agentic-dev](skills/agentic-dev/SKILL.md)

## Labs and evaluations

- [Does a skill still earn its place?](evaluations/README.md)
- [Test one change to an engineering environment](evaluations/improvement.md)
- [Replay lab · Can your verifier catch a plausible fix?](examples/replay/README.md)
- [Ask a smaller question first](examples/tool-discovery/README.md)
- [Where would you spend an afternoon on performance?](examples/traces/README.md)
- [One action and two callbacks in WinForms](examples/winforms-events/README.md)

## Patterns and tools

- [What belongs in the harness?](harness/README.md)
- [Use the handbook in any environment](integrations/README.md)
- [Tool discovery and MCP](mcp/README.md)
- [Choosing an agent workflow](patterns/README.md)
- [Engineering principles](principles/README.md)

## Playbooks

- [Engineering playbooks](playbooks/README.md)
- [Fix a reproduced defect](skills/ad-build/references/bug-fix.md)
- [Build a vertical slice](skills/ad-build/references/feature.md)
- [Plan a migration](skills/ad-build/references/multi-phase-plan.md)
- [Prototype a decision](skills/ad-build/references/prototype.md)
- [Preserve a contract](skills/ad-build/references/refactoring.md)
- [Repair a failing suite](skills/ad-build/references/repair-loop.md)
- [Simplify a changed path](skills/ad-build/references/simplify.md)
- [Coordinate independent pull requests](skills/ad-deliver/references/autopilot-full.md)
- [Verify a dependent stack](skills/ad-deliver/references/autopilot-stack.md)
- [Monitor a pull request](skills/ad-deliver/references/babysit.md)
- [Plan branch cleanup](skills/ad-deliver/references/cleanup-plan.md)
- [Prepare a focused commit](skills/ad-deliver/references/commit-change.md)
- [Prepare a pull request](skills/ad-deliver/references/opening-a-pr.md)
- [Build a review packet](skills/ad-deliver/references/pr-evidence.md)
- [Ship only the verified revision](skills/ad-deliver/references/shipping.md)
- [Audit worktrees safely](skills/ad-deliver/references/worktree-cleanup.md)
- [Evaluate an agent procedure](skills/ad-eval/references/eval.md)
- [Optimize against a budget](skills/ad-eval/references/hillclimb.md)
- [Diagnose a performance regression](skills/ad-eval/references/perf-issue.md)
- [Author a repository skill](skills/ad-improve/references/authoring-a-skill.md)
- [Preserve a lesson from a run](skills/ad-improve/references/session-lesson.md)
- [Investigate a behavior](skills/ad-investigate/references/investigation.md)
- [Diagnose a running system](skills/ad-investigate/references/runtime-forensics.md)
- [Read an existing trace](skills/ad-investigate/references/trace-forensics.md)
- [Review a change against behavior](skills/ad-verify/references/review-diff.md)
- [Check visual equivalence](skills/ad-verify/references/visual-parity.md)
- [Work to a bounded outcome](skills/agentic-dev/references/autonomous-run.md)
- [Pause at a recoverable boundary](skills/agentic-dev/references/pause-safely.md)
- [Resume a checkpoint](skills/agentic-dev/references/session-pickup.md)

## Supporting references

- [Go service checks](skills/ad-build/references/go.md)
- [Monitor a pull request stack offline](skills/ad-deliver/references/monitor.md)
- [Inspect readiness offline](skills/ad-deliver/references/queue.md)
- [Pick the right page](skills/ad-docs/references/pages.md)
- [Matched evaluation records](skills/ad-eval/references/pairs.md)
- [Check trial contamination and missing runs](skills/ad-eval/references/trial-audit.md)
- [Turn a source into a testable decision](skills/ad-research/references/evidence.md)
- [Bound a tool call](skills/ad-tools/references/call.md)
- [Local issue intake](skills/ad-triage/references/intake.md)
- [Connecting a trusted report adapter](skills/ad-triage/references/mcp.md)
- [Feature map template](skills/ad-verify/references/map.md)
- [Bounded retry exploration](skills/ad-verify/references/model.md)
- [Engineering decisions](skills/agentic-dev/references/principles.md)

## Research and credit

- [Credit and licensing](ATTRIBUTION.md)
- [Source map](attributions/README.md)
- [Research notes](research/README.md)
