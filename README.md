# Agentic development

**How to give a coding agent enough evidence to know when to stop.**

A customer reports that a single shipment reduced inventory twice. An agent adds a check for consecutive duplicate messages. Its new test passes. The patch still loses stock when *another shipment arrives between the two copies*.

That gap is the subject of this guide. It follows one bug from a vague report through reproduction, evaluation, architectural checks, review and release. The running example uses synthetic data. You can try it locally without an AI account, database or network connection.

[Start reading](docs/01-trust.md) · [Run the replay lab](examples/replay/README.md) · [Use the review template](docs/07-field-guide.md) · [Jump to the video notes](docs/08-sources.md)

## Reading guide

| Chapter | Question it answers |
| --- | --- |
| 01 · [Trust and delegation](docs/01-trust.md) | Which decisions can an agent make on its own? |
| 02 · [Runtime verification](docs/02-verification.md) | What observation would disprove the proposed fix? |
| 03 · [Skills and evaluations](docs/03-evaluations.md) | How can we tell whether a new instruction actually helps? |
| 04 · [Cloud agents and MCP](docs/04-orchestration.md) | How do we turn an incoming report into a reproducible investigation? |
| 05 · [Architecture and CI](docs/05-architecture.md) | Which recurring review comments belong in code? |
| 06 · [Delivery, cost and risk](docs/06-delivery.md) | When does greater autonomy pay for itself? |
| 07 · [Field guide](docs/07-field-guide.md) | What should go in the task, evidence report and rollout plan? |
| 08 · [Video notes and references](docs/08-sources.md) | What did Tan actually report, and what remains unproven? |

## Try one experiment

From the repository root, run the following with Python 3.10 or newer.

```sh
python3 examples/replay/replay.py compare
```

The command runs three implementations against the same cases. Look at the row for `interleaved`. Two implementations pass the easy duplicate test. Only one passes the interleaved case. The [lab](examples/replay/README.md) also includes a Go implementation and an exercise that breaks a seemingly reasonable fix.

## Where the ideas came from

This is an independent reading of Lauren Tan’s [*SpaceX AI Engineer Lauren Tan: Part 1*](https://www.youtube.com/watch?v=XALMxKMRFS8), uploaded by Agentic AI on December 3, 2026. The guide draws on the timestamped transcript. The examples, decision tables, measurements and rollout recommendations are original teaching material. They do not describe an employer’s production environment.

The most useful place to start in the recording is [05:39](https://www.youtube.com/watch?v=XALMxKMRFS8&t=339s), where Tan explains what an agent needs to observe for itself.
