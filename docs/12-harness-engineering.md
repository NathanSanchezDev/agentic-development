# 12 · How much does an agent need to read?

A shipment has been deducted twice. You ask an agent to find the shortest sequence that reproduces the bug. Should its tool send back every inventory balance after every delivery, or can it return one failing sequence and a count of the cases checked?

The answer depends on what you want to decide next. A single example can disprove a fix. Estimating how often the fix fails takes more evidence.

An **agent harness** is the software around a model that supplies instructions, exposes tools, runs actions and decides which results to send back. This chapter looks at one design choice you can test in a small repository. **How much of the work can a local program finish before the model needs to make another decision?**

## Watch the experiment

Philipp Schmid of Google DeepMind presented [*I deleted 90% of my harness (And It Got Better)*](https://www.youtube.com/watch?v=AnUH-wLTizU) at AI Engineer Code Summit 2026. AI Engineer published the recording on December 7, 2026. The viewing guide draws on the [organizer’s slides and chapter notes](https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got) and the recording’s chapter markers.

If you have five minutes, start at [06:18](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s) and watch through the billing demo. Watch for where the model pauses to decide what to do next.

| Jump to | What to look for | A question for your own agent |
| --- | --- | --- |
| [02:52](https://www.youtube.com/watch?v=AnUH-wLTizU&t=172s) | Schmid rebuilds the agent around a sandboxed shell. | Which tools add a capability, and which duplicate commands already available? |
| [05:42](https://www.youtube.com/watch?v=AnUH-wLTizU&t=342s) | Instructions consume context before the first task starts. | Which rule prevents a failure you can reproduce? |
| [06:18](https://www.youtube.com/watch?v=AnUH-wLTizU&t=378s) | Several configurations finish similar amounts of work at different costs. | Do you count failed attempts in the cost of a verified result? |
| [09:11](https://www.youtube.com/watch?v=AnUH-wLTizU&t=551s) | Two models tackle the same billing parameter rename with different tools. | Does changing the interface change either model’s behavior? |
| [11:11](https://www.youtube.com/watch?v=AnUH-wLTizU&t=671s) | Several predictable operations can run together. | Which intermediate outputs could change the next action? |
| [13:58](https://www.youtube.com/watch?v=AnUH-wLTizU&t=838s) | The discussion turns to composing MCP operations in code. | Where are permissions enforced if a program makes several calls? |

### Read the results carefully

In the [four-way comparison around 08:40](https://www.youtube.com/watch?v=AnUH-wLTizU&t=520s), Schmid held Gemini 4 Argon fixed across roughly 350 tasks. Scores ranged from 69.4% to 74.9%. The shell with a media viewer cost $2.33 per task, compared with $5.33 for the shell alone. **Adding a tool produced the lowest reported cost.** A viewer can show a screenshot directly. Reading the image file as terminal text wastes context and gives the model little useful visual information.

Each configuration ran each task once. The scores give a reason to repeat the experiment before ranking the configurations by accuracy. The 90% in the talk title describes how much machinery Schmid removed. It gives us no estimate of what another deployment might save.

The [billing demo around 10:12](https://www.youtube.com/watch?v=AnUH-wLTizU&t=612s) is a separate experiment. All four runs passed. With the shell, token use barely moved for Flash and fell substantially for Carbon. Carbon could make the related edits in one script. That difference suggests a useful habit when you change models. Revisit the tool choices you made for the previous one.

For more background, read Schmid’s [September 2026 article on how models use Bash](https://www.philschmid.de/superhuman-bash). The replay below is an independent exercise built for this repository.

## Run the experiment locally

Use Python 3.10 or newer from the repository root. There are no model calls, credentials or network requests.

```sh
python3 -B tools/harness_lab.py
python3 -B tools/harness_lab.py --depth 5
```

Each invocation prints two JSON lines. The `last` consumer remembers only the previous delivery. The `scoped` consumer remembers shipment IDs separately for each warehouse during a replay. Both see every ordered combination of three possible deliveries, starting with the empty sequence. At depth four, each consumer sees 1 + 3 + 9 + 27 + 81 = 121 cases.

The [lab](../tools/harness_lab.py) compares two possible tool responses for **the same consumer and depth**. Read across each row.

| Depth | Consumer | Cases checked | Full response in bytes | Compact response in bytes | First failure |
| ---: | --- | ---: | ---: | ---: | --- |
| 4 | `last` | 121 | 44,570 | 241 | `3-3` |
| 4 | `scoped` | 121 | 44,570 | 36 | None |
| 5 | `last` | 364 | 163,158 | 241 | `3-3` |
| 5 | `scoped` | 364 | 163,158 | 36 | None |

**Full response.** For every case, include the name, starting balances, input events and both expected and observed balances after each event. The lab computes expected balances incrementally, remembering each ID once per warehouse.

**Compact response.** The [existing checker](../skills/ad-verify/scripts/explore.py) recomputes expected stock from each sequence prefix. It returns the total checked and the first discrepancy, including the input up to that point and both balances. It keeps checking after the first failure. Missing or unordered results invalidate the run.

The lab derives the answer from the full trace and stops if it disagrees with the checker. Both paths use the same [observed histories](../examples/replay/stream.py). They assume a fixed quantity for each shipment ID within a warehouse. If you extend the generator to allow conflicting quantities, define the business rule first.

Both sizes use UTF-8 JSON with sorted keys and no optional whitespace. They exclude the surrounding measurement record printed by the CLI. The lab builds the full trace in memory. It measures what a tool could **send** to a model. It tells us nothing directly about memory savings, latency, billed tokens or the quality of a model’s diagnosis.

### Diagnose case 3-3

The west warehouse starts with ten units. East stays at ten throughout.

| Delivery to west | Expected west | Observed with `last` | What happened |
| --- | ---: | ---: | --- |
| A ships two | 8 | 8 | The first delivery is valid. |
| B ships one | 7 | 7 | B replaces A in the consumer’s memory. |
| A repeats | 7 | 5 | The consumer charges for A again. |

The generator tries shorter sequences first. That makes this a shortest counterexample in the generated set. It need not be the only one. The passing control rules out a checker that simply flags every implementation. It leaves open what happens after a restart, during concurrent processing or after a partial write.

Now ask **how many sequences fail**. The 241-byte answer cannot tell you. The `checked` field counts all inputs. If you need a failure rate for this corpus, have the checker count failing cases once each, even when a case has several wrong snapshots. Keep the first example for diagnosis. Production frequency would also require evidence about real traffic.

## Apply the practice with any agent

[Lauren Tan’s verification approach](08-sources.md) asks what the agent can observe to support its claim. Schmid’s experiment adds a second question. Once you know what evidence matters, how much of it should travel through the model?

Try this prompt in the checkout.

> Follow the evaluation procedure in skills/ad-eval/SKILL.md. Run python3 -B tools/harness_lab.py at depths 4 and 5. Explain the first wrong balance from the compact result. Identify a question the result cannot answer. Check that the passing control stays clean. Keep the checkout unchanged and separate measured bytes from any projected savings.

For a real harness change, use [matched behavior trials](11-behavior-trials.md). The offline lab checks the data contract. A separate trial tests whether a model can use it.

To prepare the exact payloads, run these commands in the evaluator’s checkout. Each prints one JSON value. Give each session only its assigned value in a clean workspace. Keep the answer key, the chapter and the other response outside that workspace.

```sh
python3 -B tools/harness_lab.py --mode last --response full
python3 -B tools/harness_lab.py --mode last --response compact
```

Use the same task for both sessions. Repeat with `--mode scoped` for a passing control.

> West and east each start with ten units. Within a warehouse, a shipment ID should reduce stock only once. From the supplied replay evidence, report the number of sequences checked, the shortest failing delivery sequence you can establish, and the first wrong balance. Can you tell how many sequences failed? State any missing evidence.

1. **Choose the decision and grade it in advance.** For diagnosis, require the correct warehouse, event order, expected and actual balances. Include a passing case and a question about frequency. Reject invented counts and unauthorized edits.
2. **Change one thing.** Give one session the full trace and another the compact result. Keep the model version, repository revision, prompt, permissions, time limit and access to follow-up evidence identical. Use fresh sessions, randomize order and repeat each pair. Reserve unseen cases for the final comparison.
3. **Preserve a way to inspect more.** Let either session fetch a case by ID or request an aggregate. Include those follow-up calls in the totals. A small first response can create expensive extra turns.
4. **Grade independently.** Verify each answer against the fixture and inspect the working tree. Match every attempt to the original manifest. Record timeouts and unavailable evidence. Use the [paired-results checker](../skills/ad-eval/references/pairs.md) for outcomes and keep usage data alongside it.
5. **Decide with the full bill.** For each version, divide total spend across all attempts, including failures and retries, by independently verified successes. With zero successes, report the ratio as undefined. Report success counts, critical failures, latency, model calls, cached and uncached input tokens and output tokens separately. If usage is unavailable, leave cost unknown.

For example, a baseline that spends $12 on ten attempts and passes eight costs $1.50 per verified success. A candidate that spends $9 and passes five costs $1.80 per verified success. A lower bill for the batch can hide a worse outcome. These numbers are illustrative.

## Decide what to keep

| Situation | A reasonable first change | Reason to keep more structure |
| --- | --- | --- |
| A local test emits thousands of lines | Return the exit status, failing test names and a short excerpt. Keep a reference to the log. | A truncated log may hide a setup failure. Indicate truncation and preserve access to the original. |
| A rename touches many files | Find callers, apply the mechanical edit in a disposable checkout and run the focused checks. | Stop for a decision if the rename changes a public contract or units. |
| A review depends on a screenshot | Offer an image viewer. | The model needs the visual content. |
| An MCP operation can publish or modify data | Allow local code to prepare a proposed change. | Keep authorization, validation and audit records with the service that performs the write. |

Keep the old path available while comparing outcomes. Roll back if a critical case regresses, evidence goes missing or the candidate needs broader permissions to pass. See [delivery, cost and risk](06-delivery.md) for the rollout decision.

[Back to the reading guide](../README.md#reading-guide) · [Regression tests](../tests/test_harness_lab.py) · [Credits](../ATTRIBUTION.md)
