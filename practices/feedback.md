# Turn recurring agent mistakes into fast feedback

Use when an agent keeps choosing the wrong command, missing a setup step or claiming success after a partial test.

## What changed for Mitchell Hashimoto

In [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey), Hashimoto describes doing work himself and repeating it with an agent. That gave him a reference result, a feel for which tasks were easy to delegate and a record of where he had to intervene. He later addressed recurring failures with small project instructions and programs that show an agent when it is wrong. His [Ghostty inspector instructions](https://github.com/ghostty-org/ghostty/blob/ca07f8c3f775fe437d46722db80a755c2b6e6399/src/inspector/AGENTS.md) show how local the guidance can be.

## Try it on one real task

Choose a completed, low-risk change. Recreate its starting revision in an isolated workspace. Keep the accepted solution out of the agent’s context. Write down what a reviewer would observe if the change were correct.

1. Give the agent the original task. Record each correction you make and the earliest observation that could have prevented it.
2. Classify the first failure. A missing dependency belongs in environment setup. A wrong command belongs near the command’s entry point. An invalid state that a program can detect belongs in a check. An ambiguous business rule needs a decision.
3. Change one thing. Retry in a clean workspace on the original case and a neighboring case. Count interventions, time to first useful failure and verified outcomes.
4. Give another engineer the instructions without the session history. If they still need your local shell aliases, the environment remains underspecified.

## Exercise

Run `python3 -B tools/pilot.py` here. It compares two consumers and exits successfully when its experiment works. The deliberately broken consumer still loses stock. Ask the agent to evaluate the last-ID consumer specifically. It should cite five observed units versus seven expected. A successful process exit alone is insufficient.

**Keep or revert.** Keep a check if it catches the original false claim and accepts the scoped control. Remove duplicate wording when the check gives a more precise failure. Revisit any environment-specific instruction when the build changes.

[Capture a lesson](../skills/ad-improve/references/session-lesson.md) · [Record a trial](../evaluations/improvement.md)
