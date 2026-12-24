# Source map

[Credit and licenses](../ATTRIBUTION.md) · [Lauren Tan’s 85 mappings](../docs/10-upstream-map.md) · [Research notes](../research/README.md)

This map separates the sources of the practices from the local implementations. Links to repositories use reviewed revisions. A file’s presence in a repository identifies where we found it. Individual ideas can have earlier contributors.

## Lauren Tan

[pstack 0.15.51](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack) informed the first nine skills, 24 decision rules and 22 playbooks. The [MIT notice](../skills/agentic-dev/LICENSE.pstack) travels with the pack. [The video notes](../docs/08-sources.md) distinguish the speaker’s observations from this repository’s examples.

## Philipp Schmid

[ia-agents](https://github.com/philschmid/ia-agents/tree/08e3fc14ae0587e2aa9019823fab86ee31c193ee) is an Apache-2.0 repository. We used its project guidance as a design reference. The application framework, vendor APIs, command templates and runtime configuration remain upstream.

### Seven workflows

| Upstream | Local playbook | Local decision |
| --- | --- | --- |
| [clean-git](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/clean-git.md) | [Plan branch cleanup](../skills/ad-deliver/references/cleanup-plan.md) | Require ownership and integration evidence before ordinary cleanup. |
| [code-simplifier](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/code-simplifier.md) | [Simplify a changed path](../skills/ad-build/references/simplify.md) | Reject a shorter implementation when it changes an observable contract. |
| [commit](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/commit.md) | [Prepare a focused commit](../skills/ad-deliver/references/commit-change.md) | Protect unrelated staged work and check the exact snapshot. |
| [pr](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/pr.md) | [Build a review packet](../skills/ad-deliver/references/pr-evidence.md) | Connect each claim to the head revision and state recovery limits. |
| [review-changes](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/review-changes.md) | [Review a change against behavior](../skills/ad-verify/references/review-diff.md) | Review staged, unstaged and relevant new files with a falsifying test. |
| [revise-session](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/revise-session.md) | [Preserve a lesson from a run](../skills/ad-improve/references/session-lesson.md) | Prefer an executable regression check over a standing instruction. |
| [test-and-fix](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/workflows/test-and-fix.md) | [Repair a failing suite](../skills/ad-build/references/repair-loop.md) | Bound retries, freeze expectations and separate setup failure from a defect. |

### Skills and roles

| Upstream | Local destination | Scope |
| --- | --- | --- |
| [context7](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/skills/context7/SKILL.md) | [Research](../skills/ad-research/SKILL.md) | Accept any authoritative versioned source and check the installed build |
| [self-learning](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/skills/self-learning/SKILL.md) | [Evidence record](../skills/ad-research/references/evidence.md) | Separate a one-time answer from a durable instruction |
| [skill-creator](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/skills/skill-creator/SKILL.md) | [Authoring](../skills/ad-improve/references/authoring-a-skill.md) and [evaluation](../evaluations/README.md) | Extend the existing authoring route instead of duplicating it |
| [docs-writer](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/skills/docs-writer/SKILL.md) | [Documentation](../skills/ad-docs/SKILL.md) | Check the page from a clean starting point without a site generator |
| [file-explorer](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/subagents/file-explorer.md) | [Explorer](../agents/explorer.md) | Trace one effect with read-only access |
| [code-reviewer](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/subagents/code-reviewer.md) | [Reviewer](../agents/reviewer.md) | Tie each finding to an input and a revision |
| [agent-browser](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/.agent/subagents/agent-browser.md) | [Browser verifier](../agents/browser-verifier.md) | Observe a permitted flow using the available browser |

The [packaged skill creator](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/packages/agent/skills/skill-creator/SKILL.md) duplicates the project definition at this revision and counts once. The [ia-agents acknowledgements](https://github.com/philschmid/ia-agents/blob/08e3fc14ae0587e2aa9019823fab86ee31c193ee/README.md#acknowledgements) credit Mario Zechner’s pi-mono for agent loop and event streaming ideas.

### Related repositories

- [Self-learning skill](https://github.com/philschmid/self-learning-skill/tree/09474fa110e80cf1aeb27d0ac3b64c8420e7af9f) (Apache-2.0) informed the research procedure. Schmid acknowledges Hyperbrowser’s examples. The local procedure requires a verification boundary before saving guidance.
- [MCP CLI](https://github.com/philschmid/mcp-cli/blob/d77672a1ce800ec3fec1f43829909badb2ffbd32/SKILL.md) (MIT) informed [tool discovery](../skills/ad-tools/SKILL.md). The example is original Python over the local replay. It embeds no CLI code or server configuration.
- [Agentic pattern notebook](https://github.com/philschmid/gemini-samples/blob/8fbb1f64cde91c5fe4a7b6544f829f16e60173c2/guides/agentic-pattern.ipynb), [engineering workshop](https://github.com/philschmid/gemini-2.5-ai-engineering-workshop/tree/e96ba5420d1ad6e8f1e5d43654df913915a560e0), [sandbox example](https://github.com/philschmid/code-sandbox-mcp/tree/6fed15e23a10f866050df83fae8c0dbcf26ed7a6) and [benchmark index](https://github.com/philschmid/ai-agent-benchmark-compendium/tree/2401142c9923735261e5f6ff7c29f1fcfb7d2e81) are further reading. No notebook, container, benchmark dataset or model dependency is bundled.

For an update, compare the pinned file inventory, licensing and acknowledgements. Link new material to a local decision and a check. Keep upstream attribution separate from claims about measured local behavior.

## Further engineering practices

See the [field guide index](../practices/README.md) for the eight additional authors. Each guide distinguishes published practice from the proposed experiment and links upstream work. Stripe’s article describes internal systems. The public goose project is an ancestor of their implementation.

## Legacy environments

The [recording guide](../environments/talks.md) credits Marcel de Vries, GitLab, the .NET channel, Brian Lagunas, Emily Bache and Krystal Folkes. The modules cite the Prism Library, Microsoft, GitHub and GitLab documentation and link to pinned public examples. The [Lauren Tan mapping](../environments/lauren-tan.md), test cases, prompts and [WinForms exercise](../examples/winforms-events/README.md) are original handbook applications.
