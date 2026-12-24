# The pstack adaptation map

[Decision audit and challenge cases](13-pstack-audit.md) · [Choose a skill](../skills/README.md) · [Source and credit](../ATTRIBUTION.md)

This review covers 63 SKILL.md files and 22 playbooks at [pstack 0.15.51](https://github.com/cursor/plugins/tree/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack). Lauren Tan’s three Benny files are separate from the 60 core definitions. Each row links the specific upstream revision to the procedure or decision in this repository. The middle column describes the original. The last link opens the adaptation.

Our adaptation consolidates overlapping triggers into nine skills. It replaces fixed model panels with capability checks and explicit reviewer roles. The queue, intake, measurement and state helpers operate on local input. They do not grant merge rights, run a hosted bot or reproduce a prover. See [the implementation boundaries](../integrations/README.md#limits) before running a workflow.

## Workflows

### Coordination and session context

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [poteto-mode](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/SKILL.md) | Upstream coordinates task playbooks, role assignment and checks in one lead session. | [Choose a workflow](../skills/agentic-dev/SKILL.md#poteto-mode) |
| [poteto-help](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-help/SKILL.md) | A help request should teach invocation without triggering a potentially expensive run. | [Help](../skills/agentic-dev/SKILL.md#poteto-help) |
| [setup-pstack](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/setup-pstack/SKILL.md) | Upstream persists per-role model and budget choices in Cursor rules. | [Capability check](../skills/agentic-dev/SKILL.md#setup-pstack) |
| [figure-it-out](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/figure-it-out/SKILL.md) | A novel assignment needs a procedure whose evidence can be audited. | [Unfamiliar work](../skills/agentic-dev/SKILL.md#figure-it-out) |
| [swarm](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/swarm/SKILL.md) | The source distinguishes partitioned work, races and mixed trials, including missing results. | [Independent work](../skills/agentic-dev/SKILL.md#swarm) |
| [show-me-your-work](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/show-me-your-work/SKILL.md) | A stable, auditable evidence trail connects choices to observed results. | [Decision record](../skills/agentic-dev/SKILL.md#show-me-your-work) |
| [recall](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/recall/SKILL.md) | The source rebuilds a focused snapshot from prior records and current status. | [Recover context](../skills/agentic-dev/SKILL.md#recall) |

### Investigation and implementation

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [how](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/how/SKILL.md) | The execution path needs evidence from the actual codebase. | [Trace execution](../skills/ad-investigate/SKILL.md#how) |
| [why](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/why/SKILL.md) | Historical motivation requires author evidence beyond current implementation. | [Recover rationale](../skills/ad-investigate/SKILL.md#why) |
| [blast-radius](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/blast-radius/SKILL.md) | A review must search for breakage beyond edited lines and challenge its own safety claim. | [Change impact](../skills/ad-investigate/SKILL.md#blast-radius) |
| [architect](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/architect/SKILL.md) | The source compares shapes by ownership and how much a caller must know. | [Choose boundaries](../skills/ad-build/SKILL.md#architect) |
| [tdd](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/tdd/SKILL.md) | A cheap reproducible defect should yield an executable regression before the correction. | [Fail first](../skills/ad-build/SKILL.md#tdd) |
| [typescript-best-practices](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/typescript-best-practices/SKILL.md) | The original ties type discipline to parsing, exhaustive variants and diagnostics. | [TypeScript boundaries](../skills/ad-build/SKILL.md#typescript-best-practices) |

### Verification and evaluation

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [create-verification-skill](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/create-verification-skill/SKILL.md) | A generated skill needs a tested launch path, health check, feature map and runtime evidence. | [Create a verifier](../skills/ad-verify/SKILL.md#create-verification-skill) |
| [maintain-verification-skill](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/maintain-verification-skill/SKILL.md) | A source audit and a live pass distinguish a stale feature map from an application regression. | [Refresh a verifier](../skills/ad-verify/SKILL.md#maintain-verification-skill) |
| [create-formal-verification-skill](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/create-formal-verification-skill/SKILL.md) | The original selects a high-impact property and binds the proof to actual transitions. | [Bound a property](../skills/ad-verify/SKILL.md#create-formal-verification-skill) |
| [maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/maintain-formal-verification-skill/SKILL.md) | A green proof can refer to obsolete atomic steps after a production change. | [Check model drift](../skills/ad-verify/SKILL.md#maintain-formal-verification-skill) |
| [statechart](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/statechart/SKILL.md) | The upstream renderer presents TLA+ or Lean results and exposes proof gaps. | [Explain a counterexample](../skills/ad-verify/SKILL.md#statechart) |
| [interrogate](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/interrogate/SKILL.md) | Findings survive when an adversarial case proves a regression. | [Challenge a patch](../skills/ad-verify/SKILL.md#interrogate) |
| [arena](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/arena/SKILL.md) | The original frames one brief, compares independent candidates, then tests selected improvements. | [Compare designs](../skills/ad-eval/SKILL.md#arena) |
| [benchmark-checklist](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/benchmark-checklist/SKILL.md) | The source questions tuning, bottlenecks, plausible limits, workload completeness and noise. | [Audit a performance claim](../skills/ad-eval/SKILL.md#benchmark-checklist) |

### Communication and documentation

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [make-bot-ui](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/make-bot-ui/SKILL.md) | The original connects a small browser form to a server-side webhook and keeps the sender credential off the page. | [Design a manual trigger](../skills/ad-triage/SKILL.md#make-bot-ui) |
| [in-your-own-words](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/in-your-own-words/SKILL.md) | A short playback catches misunderstandings before implementation. | [Restate the goal](../skills/ad-explain/SKILL.md#in-your-own-words) |
| [bro](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/bro/SKILL.md) | The source uses the last answer as the scope for a plain-language rewrite. | [Simplify](../skills/ad-explain/SKILL.md#bro) |
| [teach](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/teach/SKILL.md) | The teaching procedure joins current mechanics with supported historical reasons. | [Teach one path](../skills/ad-explain/SKILL.md#teach) |
| [reframe](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/reframe/SKILL.md) | The original grounds professional vocabulary in the actual artifact and usage. | [Find precise terms](../skills/ad-explain/SKILL.md#reframe) |
| [ketchup](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/ketchup/SKILL.md) | The upstream brief covers a bounded conversation interval and pending decisions. | [Catch up](../skills/ad-explain/SKILL.md#ketchup) |
| [ketchup-video](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/ketchup-video/SKILL.md) | The original translates a change briefing into a timed, subtitled video with legibility checks. | [Storyboard or render](../skills/ad-explain/SKILL.md#ketchup-video) |
| [technical-writing](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/technical-writing/SKILL.md) | The source separates tutorials, operational instructions, reference and explanation. | [Write for the task](../skills/ad-explain/SKILL.md#technical-writing) |
| [unslop](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/unslop/SKILL.md) | The source removes repetitive patterns while preserving the writer’s intent. | [Edit for specificity](../skills/ad-explain/SKILL.md#unslop) |

### Process improvement

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [automate-me](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/automate-me/SKILL.md) | Upstream mines working history to draft a personal routing skill. | [Capture a working style](../skills/ad-improve/SKILL.md#automate-me) |
| [reflect](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/reflect/SKILL.md) | The source routes durable corrections into existing skills instead of proliferating instructions. | [Learn from a run](../skills/ad-improve/SKILL.md#reflect) |
| [correct](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/correct/SKILL.md) | The original prioritizes architecture, types, lints and tests over prose. | [Prevent recurrence](../skills/ad-improve/SKILL.md#correct) |
| [no-comments](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/no-comments/SKILL.md) | The upstream reviewer flags redundant narration and looks for constraints hidden in comments. | [Audit comments](../skills/ad-improve/SKILL.md#no-comments) |
| [no-prose](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/no-prose/SKILL.md) | Upstream evaluates whether removing instructions harms outcomes after structural checks are in place. | [Audit instructions](../skills/ad-improve/SKILL.md#no-prose) |
| [sharpen](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/sharpen/SKILL.md) | The source deepens a request by naming better evidence while preserving the original scope. | [Refine a brief](../skills/ad-improve/SKILL.md#sharpen) |

## Benny automations

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [setup-benny](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/automations/benny/skills/setup-benny/SKILL.md) | Upstream separates configuration, source-thread routing, control adapters and a harmless preflight. | [Prepare intake](../skills/ad-triage/SKILL.md#setup-benny) |
| [triage-issue-reports](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/automations/benny/skills/triage-issue-reports/SKILL.md) | The source distinguishes bugs, performance, features, questions and rerouting before any ticket action. | [Classify a report](../skills/ad-triage/SKILL.md#triage-issue-reports) |
| [reproduce-and-fix-issues](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md) | A trusted triage verdict, ownership and an existing fix determine whether to attempt a patch. | [Reproduce or defer](../skills/ad-triage/SKILL.md#reproduce-and-fix-issues) |

## Engineering principles

### Decisions and boundaries

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [principle-attack-the-premise](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-attack-the-premise/SKILL.md) | Repeated failures can share a faulty premise. | [Test the assumption](../skills/agentic-dev/references/principles.md#principle-attack-the-premise) |
| [principle-boundary-discipline](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-boundary-discipline/SKILL.md) | Separate untrusted transport input from domain values. | [Parse at ingress](../skills/agentic-dev/references/principles.md#principle-boundary-discipline) |
| [principle-build-the-lever](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-build-the-lever/SKILL.md) | A reusable tool can make a broad transformation repeatable. | [Automate a repeated check](../skills/agentic-dev/references/principles.md#principle-build-the-lever) |
| [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) | Structural constraints can replace recurring reminders. | [Encode a rule](../skills/agentic-dev/references/principles.md#principle-encode-lessons-in-structure) |
| [principle-exhaust-the-design-space](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-exhaust-the-design-space/SKILL.md) | Premature commitment can hide a better design. | [Explore real alternatives](../skills/agentic-dev/references/principles.md#principle-exhaust-the-design-space) |
| [principle-experience-first](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-experience-first/SKILL.md) | Judge outcomes where a person or API client experiences them. | [Observe the consumer](../skills/agentic-dev/references/principles.md#principle-experience-first) |
| [principle-explain-the-number](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-explain-the-number/SKILL.md) | A number needs a denominator, a limiter and a decision. | [Qualify measurements](../skills/agentic-dev/references/principles.md#principle-explain-the-number) |
| [principle-fix-root-causes](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-fix-root-causes/SKILL.md) | The first invalid decision can precede the visible symptom. | [Locate the first error](../skills/agentic-dev/references/principles.md#principle-fix-root-causes) |

### Context and domain design

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [principle-foundational-thinking](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-foundational-thinking/SKILL.md) | Data shapes and concurrency determine how later layers behave. | [Start with access patterns](../skills/agentic-dev/references/principles.md#principle-foundational-thinking) |
| [principle-guard-the-context-window](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-guard-the-context-window/SKILL.md) | Large runs need bounded phases and compact handoffs. | [Limit context](../skills/agentic-dev/references/principles.md#principle-guard-the-context-window) |
| [principle-laziness-protocol](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-laziness-protocol/SKILL.md) | Small changes and a single policy owner reduce divergence. | [Centralize decisions](../skills/agentic-dev/references/principles.md#principle-laziness-protocol) |
| [principle-make-operations-idempotent](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-make-operations-idempotent/SKILL.md) | A repeated operation should converge after partial completion. | [Reconcile after interruption](../skills/agentic-dev/references/principles.md#principle-make-operations-idempotent) |
| [principle-migrate-callers-then-delete-legacy-apis](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Deletion follows coordinated caller migration where compatibility allows it. | [Retire an interface](../skills/agentic-dev/references/principles.md#principle-migrate-callers-then-delete-legacy-apis) |
| [principle-minimize-reader-load](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-minimize-reader-load/SKILL.md) | Tracing cost includes mutable state as well as indirection. | [Reduce hidden dependencies](../skills/agentic-dev/references/principles.md#principle-minimize-reader-load) |
| [principle-model-the-domain](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-model-the-domain/SKILL.md) | A domain model can rule out contradictory flags. | [Represent valid states](../skills/agentic-dev/references/principles.md#principle-model-the-domain) |
| [principle-never-block-on-the-human](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-never-block-on-the-human/SKILL.md) | Reversible execution choices can proceed while consequential decisions remain open. | [Advance independent work](../skills/agentic-dev/references/principles.md#principle-never-block-on-the-human) |

### Outcomes and verification

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [principle-outcome-oriented-execution](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-outcome-oriented-execution/SKILL.md) | A migration needs explicit completion boundaries. | [Verify the final state](../skills/agentic-dev/references/principles.md#principle-outcome-oriented-execution) |
| [principle-prove-it-works](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-prove-it-works/SKILL.md) | Successful execution alone is weak evidence. | [Observe the result](../skills/agentic-dev/references/principles.md#principle-prove-it-works) |
| [principle-redesign-from-first-principles](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-redesign-from-first-principles/SKILL.md) | New requirements can invalidate an earlier assumption. | [Reconsider the design](../skills/agentic-dev/references/principles.md#principle-redesign-from-first-principles) |
| [principle-separate-before-serializing-shared-state](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) | Independent facts rarely need a shared mutable file. | [Isolate writers](../skills/agentic-dev/references/principles.md#principle-separate-before-serializing-shared-state) |
| [principle-sequence-verifiable-units](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-sequence-verifiable-units/SKILL.md) | Each intermediate change should have a meaningful check. | [Choose checkpoints](../skills/agentic-dev/references/principles.md#principle-sequence-verifiable-units) |
| [principle-subtract-before-you-add](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-subtract-before-you-add/SKILL.md) | Reducing existing complexity may eliminate a new mechanism. | [Remove needless paths](../skills/agentic-dev/references/principles.md#principle-subtract-before-you-add) |
| [principle-test-behavior-not-implementation](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) | Good tests withstand internal changes but catch visible breakage. | [Test the contract](../skills/agentic-dev/references/principles.md#principle-test-behavior-not-implementation) |
| [principle-type-system-discipline](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/principle-type-system-discipline/SKILL.md) | Types help prevent invalid states and swapped values. | [Separate identities](../skills/agentic-dev/references/principles.md#principle-type-system-discipline) |

## Playbooks

### Investigation and repairs

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [investigation](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/investigation.md) | The source separates explanation from a change request and grounds the answer in code or history. | [Investigate a behavior](../skills/ad-investigate/references/investigation.md) |
| [runtime-forensics](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) | Live diagnosis starts from an observed signal and ends with a mechanism that can be challenged. | [Diagnose a running system](../skills/ad-investigate/references/runtime-forensics.md) |
| [trace-forensics](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/trace-forensics.md) | The original preserves a supplied artifact and separates analysis from collecting a fresh run. | [Read an existing trace](../skills/ad-investigate/references/trace-forensics.md) |
| [bug-fix](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/bug-fix.md) | The source requires a real reproduction, discrimination among hypotheses and verification on the same surface. | [Fix a reproduced defect](../skills/ad-build/references/bug-fix.md) |
| [feature](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/feature.md) | Upstream identifies shared contracts, independent work and the smallest testable path before implementation. | [Build a vertical slice](../skills/ad-build/references/feature.md) |
| [multi-phase-plan](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) | The plan is the deliverable and includes dependency order and review boundaries. | [Plan a migration](../skills/ad-build/references/multi-phase-plan.md) |
| [refactoring](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/refactoring.md) | The source requires a fixed behavioral oracle and a measurable reduction in complexity. | [Preserve a contract](../skills/ad-build/references/refactoring.md) |
| [prototype](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/prototype.md) | A disposable experiment should settle a design choice before production investment. | [Prototype a decision](../skills/ad-build/references/prototype.md) |

### Verification and session management

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [visual-parity](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/visual-parity.md) | The source treats a fixed reference as the specification and checks the rendered output. | [Check visual equivalence](../skills/ad-verify/references/visual-parity.md) |
| [authoring-a-skill](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) | The source validates routing, referenced files and behavior and removes unnecessary text. | [Author a repository skill](../skills/ad-improve/references/authoring-a-skill.md) |
| [eval](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/eval.md) | The source freezes paired controls, masks labels, scores objective checks first and separates tuning from promotion. | [Evaluate an agent procedure](../skills/ad-eval/references/eval.md) |
| [perf-issue](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/perf-issue.md) | A baseline and comparable rerun on the user path are required to support an improvement claim. | [Diagnose a performance regression](../skills/ad-eval/references/perf-issue.md) |
| [hillclimb](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/hillclimb.md) | The original keeps a frozen harness, one hypothesis per attempt and a record of rejected changes. | [Optimize against a budget](../skills/ad-eval/references/hillclimb.md) |
| [autonomous-run](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autonomous-run.md) | The original drives toward a verifiable predicate and records attempts without silently weakening the objective. | [Work to a bounded outcome](../skills/agentic-dev/references/autonomous-run.md) |
| [pause-safely](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/pause-safely.md) | The source snapshots owned work and the next concrete action for a cold start. | [Pause at a recoverable boundary](../skills/agentic-dev/references/pause-safely.md) |
| [session-pickup](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/session-pickup.md) | Prior reports guide the next check but cannot substitute for current state. | [Resume a checkpoint](../skills/agentic-dev/references/session-pickup.md) |

### Delivery and cleanup

| Upstream source | Design decision in pstack | Local implementation |
| --- | --- | --- |
| [opening-a-pr](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) | The source isolates the intended diff and presents a compact verification record. | [Prepare a pull request](../skills/ad-deliver/references/opening-a-pr.md) |
| [babysit](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/babysit.md) | Upstream distinguishes a single status check, review handling and readiness monitoring. | [Monitor a pull request](../skills/ad-deliver/references/babysit.md) |
| [autopilot-full](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autopilot-full.md) | The original separates writers from reviewers, ties approval to the actual patch and respects operator exclusions. | [Coordinate independent pull requests](../skills/ad-deliver/references/autopilot-full.md) |
| [autopilot-stack](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) | The original stops at verified heads and preserves dependency order. | [Verify a dependent stack](../skills/ad-deliver/references/autopilot-stack.md) |
| [shipping](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/shipping.md) | Upstream stops a dependent release at its first gap and verifies the resulting state. | [Ship only the verified revision](../skills/ad-deliver/references/shipping.md) |
| [worktree-cleanup](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) | The source reconciles workspace usage, uncommitted work and recoverability before reclaiming space. | [Audit worktrees safely](../skills/ad-deliver/references/worktree-cleanup.md) |
