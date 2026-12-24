# Engineering practices in the field

Each guide starts from an engineer’s published account or working repository. It separates their experience from a local exercise and a decision about what to keep. Follow the links in each guide to the original authors. The exercises use synthetic data.

| A problem you recognize | Who to learn from | First experiment |
| --- | --- | --- |
| I keep correcting my agent’s setup | [Mitchell Hashimoto](feedback.md) | Repeat a completed task in a clean checkout |
| We disagree on what a requirement means | [Matt Pocock](domain.md) | Write a glossary entry and test it with a counterexample |
| I cannot tell what the agent actually tested | [Simon Willison](demonstration.md) | Give a reviewer a replayable demonstration |
| More reviewers make the process slower | [Jesse Vincent](review.md) | Separate specification checks from quality review |
| I need to find expensive database work | [Scott Cooper, Sentry](traces.md) | Rank trace aggregates, then inspect a representative case |
| Engineers use a CLI and agents use MCP | [David Cramer, Sentry](interfaces.md) | Compare the same operation through both interfaces |
| Tool schemas crowd out task context | [Matt Carey, Cloudflare](discovery.md) | Try discovery followed by one bounded read |
| CI retries go on indefinitely | [Alistair Gray, Stripe](pipeline.md) | Move one predictable check ahead of the agent loop |

## Study one change at a time

1. **Get a baseline.** Pick a task you have completed by hand. Write down the expected outcome, run it from a clean environment and record where you intervene.
2. **Make the result visible.** Add a reproducible check or demo. Have another reader run it. Ask what evidence was missing.
3. **Improve one input.** Choose a project term, instruction or tool interface. Use the [trial record](../evaluations/improvement.md). Repeat in a clean environment with a new case.
4. **Review what to keep.** Track task success, unintended effects and effort. Remove redundant guidance only after the original failure stays covered. Keep project-specific conclusions close to that project.

For the earlier studies of [Lauren Tan and Philipp Schmid](../research/README.md), start with runtime verification and the cost of tool responses. To find these procedures from another workspace, use [handbook search](../integrations/handbook-search.md).

## Adapt a practice to a specific stack

Use the [environment directory](../environments/README.md) to narrow a general practice to the checks you can actually run. The [Lauren Tan crosswalk](../environments/lauren-tan.md) links timestamps and pstack procedures to independent examples.
