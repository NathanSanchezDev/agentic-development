# Engineering glossary

[Handbook](README.md) · [Topic index](INDEX.md) · [Search instructions](integrations/handbook-search.md)

[A to C](#a-to-c) · [D to H](#d-to-h) · [I to P](#i-to-p) · [R to S](#r-to-s) · [T to W](#t-to-w)

Use each definition with its linked example. A [skill](#skill) selects a capability, a [playbook](#playbook) explains how to carry it out and a [tool contract](#tool-contract) defines what a particular operation can do.

## A to C

### Acceptance criterion

A condition the user or reviewer can check to decide whether a change works. For a retry fix, one shipment must reduce inventory once even when another shipment arrives between two copies. [Specify the rule](docs/01-trust.md#specify-the-business-rule-before-the-fix).

### Agent

A system that selects actions, uses tools and observes results in pursuit of a task. The host decides which actions are actually available. [Workflow choices](patterns/README.md).

### Agent harness

The software around a model that assembles context, runs tools, handles limits and returns observations. Compare the harness and the model separately when an upgrade changes results. [Harness design](harness/README.md).

### AGENTS.md

A repository file that gives compatible assistants project-specific working instructions. Check the rules of the host you use. Access controls belong in the host and services. [This handbook’s example](AGENTS.md).

### Air gap

Isolation from external networks. A locally running editor alone says nothing about where model requests, telemetry or tools go. [Restricted organizations](environments/restricted-access.md).

### API contract

The promises a caller relies on, including accepted input, effects, returned data and failure behavior. A missing JSON property and an explicit null can mean different things. [C# API example](environments/csharp-api.md).

### Architecture decision record (ADR)

A short account of an important choice, its constraints, the alternatives considered and the consequences. Record why a shipment ID needs a warehouse scope so the next change preserves that decision. [Shared terminology](practices/domain.md).

### Baseline

The observed behavior before the proposed change, measured on a known revision under stated conditions. A baseline can contain a defect. [Run a matched comparison](evaluations/improvement.md).

### Benny

The issue automation workflows in Lauren Tan’s pstack. This handbook adapts them into local intake and reproduction procedures. [Three source mappings](docs/10-upstream-map.md#benny-automations).

### Characterization test

A test that captures what an existing system does before a change. Have the owner decide which observed behaviors must survive. [Legacy testing talks](environments/talks.md).

### Checkpoint

A record of the last verified state, outstanding effects and next safe action. After resuming, check the revision before relying on the record. [Session pickup](skills/agentic-dev/references/session-pickup.md).

### Chunking

Splitting a document into passages for retrieval. A heading and its child sections often make a more useful unit than a fixed number of characters. [Read a section](integrations/handbook-search.md#select-a-section).

### Command-line interface (CLI)

A program invoked with commands and arguments. Here the CLI lets an engineer repeat the same lookup that an agent can make through MCP. [Compare interfaces](practices/interfaces.md).

### Context engineering

Choosing which instructions, evidence and tool definitions the model needs at each decision. A first failing case may be sufficient for diagnosis but insufficient for estimating frequency. [Compare response sizes](docs/12-harness-engineering.md).

### Context window

The model’s limit on the tokens it can consider together. Irrelevant tool descriptions and repeated logs can displace important evidence. [Pick a smaller response](practices/discovery.md).

### Continuous integration (CI)

Automated checks on a specific revision. A pass on an earlier revision cannot establish that the latest change works. [Architecture and CI](docs/05-architecture.md).

### Counterexample

A concrete input that disproves a general claim. A, B, A disproves the claim that remembering the last ID catches every duplicate. [Replay the case](examples/replay/README.md).

### Critical regression

A failure serious enough to block adoption even when average results improve. Decide which failures are critical before evaluating the change. [Decision rules](evaluations/README.md#interpret-the-gate).

## D to H

### Delegation

Assigning a bounded task to a person or agent with an expected result and permission limits. A request for findings does not authorize a repair. [Role boundaries](agents/README.md).

### Deterministic check

A check intended to give the same verdict for the same controlled input. Validating a response schema is a better fit than asking a model to judge formatting repeatedly. [Workflow design](practices/pipeline.md).

### Drift

A difference between a maintained reference and the thing it describes. The build check detects when handbook headings have changed without a catalog refresh. [Refresh the catalog](integrations/handbook-search.md#refresh-the-catalog).

### Evaluation (eval)

A defined set of tasks, expected behavior and scoring rules used to compare a system or procedure. Record missing observations separately from failures. [Run an evaluation](evaluations/README.md).

### Event aggregator

A mechanism through which publishers and subscribers exchange events without direct references to one another. In Prism, inspect delivery thread and subscriber lifetime when investigating duplicate callbacks. [Prism example](environments/prism-wpf.md).

### Feature map

A route from the user’s description of a feature to a reproducible action, observable outcome and reset procedure. [Template](skills/ad-verify/references/map.md).

### Fixture

A controlled input or starting state for a test. The shipment fixture specifies initial stock, delivery order and expected balances. [View the data](examples/replay/cases.json).

### Ground truth

The trusted reference used to judge an answer. Record who established it and which versions it covers. Avoid letting a proposed fix change its own answer key. [Behavior trials](docs/11-behavior-trials.md).

### Handoff

A transfer of work with an explicit scope, evidence, unresolved questions and next owner. Permissions stay with their actual owners. [Example](agents/README.md#handoff).

### Holdout

Cases reserved for the final decision and kept out of tuning. Repeatedly rewriting a skill to pass a holdout turns it into a development set. [Evaluation procedure](skills/ad-eval/references/eval.md).

## I to P

### Idempotency

Repeating the same logical operation has the same intended effect as performing it once. The key must reflect the domain. Two warehouses can legitimately reuse a shipment ID. [Verify the effect](docs/02-verification.md).

### Integration test

A test that exercises collaborating components. The MCP round trip tests a client and server together, while a controller method alone cannot test HTTP routing. [Host-level checks](environments/csharp-api.md).

### Invariant

A property that must hold at every relevant step, such as one debit per shipment identity even after a retry. [Bounded verification](skills/ad-verify/references/model.md).

### Lexical search

Matching words in a query to text or keywords in a document. The handbook also accounts for common spellings such as C# and CSharp. When a concept is hard to find, try a concrete symptom. [Search guide](integrations/handbook-search.md).

### Model Context Protocol (MCP)

A protocol through which a client can discover and use capabilities offered by a server. The handbook exposes search and read. Its server cannot modify the project. [MCP setup](integrations/handbook-search.md#optional-local-mcp-server).

### Model-View-ViewModel (MVVM)

A UI pattern separating presentation, state and domain behavior. When a WPF view refreshes twice, trace its data context and view model instances. [Prism navigation](environments/prism-wpf.md).

### Negative control

A nearby case in which the targeted effect should be absent. A skill for database work should stay inactive during an unrelated prose edit. [Activation examples](evaluations/README.md).

### Observability

The ability to investigate system behavior using evidence such as traces, metrics and logs. A total span duration alone cannot establish request latency. [Trace exercise](examples/traces/README.md).

### Oracle

The rule or independent implementation used to compute an expected result. A second algorithm helps expose implementation mistakes but can still share a flawed assumption. [Replay checker](skills/ad-verify/references/model.md).

### Paired trial

Two runs for the same case under matched conditions, with one intentional difference. Use the same task ID and repeat number for both results. [Record format](skills/ad-eval/references/pairs.md).

### Playbook

A procedure for one decision or task, with inputs, steps and stopping conditions. A skill can route to several playbooks. [Browse procedures](playbooks/README.md).

### Prism

Here, a framework for modular WPF applications using concepts such as regions, navigation and event aggregation. Confirm which version the project uses. [Prism module](environments/prism-wpf.md).

### Prompt

The request and constraints supplied to a model for a specific task. Include the intended outcome, allowed actions and how the result can be checked. [Field guide](docs/07-field-guide.md).

### pstack

Lauren Tan’s published collection of engineering workflows, principles and playbooks. The handbook records the source revision and local decisions. [Adaptation map](docs/10-upstream-map.md).

## R to S

### Regression test

A repeatable check that protects a previously working behavior. A good check fails when the behavior it protects is deliberately broken. [Repair loop](skills/ad-build/references/repair-loop.md).

### Replay

Running an ordered sequence from a known starting state. A sequential replay can reproduce an ordering bug while leaving concurrency untested. [Shipment lab](examples/replay/README.md).

### Retrieval-augmented generation (RAG)

Answering with information retrieved for the current question. An agent can search this handbook, read one matching section and cite it. The search tool itself only returns material. [Use search from another project](integrations/handbook-search.md).

### Rollback

A planned way to restore a known state after an unsuccessful change. Reverting code may leave data effects that still need reconciliation. [Delivery and risk](docs/06-delivery.md).

### Sandbox

An isolated execution environment with explicit resource and access boundaries. Check what it can actually read, write and reach. [Restricted access](environments/restricted-access.md).

### Skill

A reusable capability defined by a trigger, instructions and supporting material. Test both whether it was selected appropriately and whether it produced the intended result. [Skill directory](skills/README.md).

### Span

One timed operation in a distributed trace. Two overlapping spans may contribute less elapsed time than their durations suggest when added together. [Trace analysis](practices/traces.md).

### Standard input and output (stdio)

Streams used to communicate with a local process. The handbook MCP client uses them to exchange protocol messages with the server. [Local transport](integrations/handbook-search.md#optional-local-mcp-server).

## T to W

### Targeting pack

Reference assemblies used to compile against a particular .NET Framework version. An installed runtime alone may leave a build without the required references. [Build preflight](environments/framework-build.md).

### Test-driven development (TDD)

Start with a failing example, implement the smallest change that makes it pass and refactor while keeping the checks green. [Build procedures](skills/ad-build/SKILL.md#tdd).

### Token

A unit of model input or output. Byte counts and token counts measure different things, so use observed usage for billing comparisons. [Harness measurements](docs/12-harness-engineering.md).

### Tool contract

The inputs, effects, result fields, error handling and authorization requirements of an operation. A matching tool name cannot establish permission to use it. [Tool selection](skills/ad-tools/SKILL.md).

### Tool discovery

Finding a capability and inspecting its contract before calling it. A catalog entry should let the agent decide whether a tool is appropriate without loading every schema. [Try a local catalog](examples/tool-discovery/README.md).

### Trace

A linked set of spans representing one request or workflow. Start from a symptom and follow the relevant operations to the first unexpected result. [Trace forensics](skills/ad-investigate/references/trace-forensics.md).

### Verification

Checking a claim against observable evidence. For a UI action, record what changed and whether an adjacent legitimate action still works. [Runtime verification](docs/02-verification.md).

### Windows Forms (WinForms)

A Windows desktop UI framework. In the included exercise a real button event reveals repeated subscriptions after rebinding. [Windows lab](examples/winforms-events/README.md).

### Windows Presentation Foundation (WPF)

A Windows UI framework often used with XAML and data binding. A WPF region navigation issue and a WinForms designer issue need different checks. [WPF troubleshooting](environments/prism-wpf.md).

### Worktree

A Git working directory associated with a repository. Multiple worktrees can isolate edits while sharing repository history. Inspect untracked and ignored files before cleanup. [Worktree audit](skills/ad-deliver/references/worktree-cleanup.md).
