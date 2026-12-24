# Give reviewers a reproducible demonstration

Use when tests pass but a reviewer still needs to see the behavior that a user will encounter.

## What changed for Simon Willison

Willison describes a gap between automated checks and demonstrating a working feature in [his introduction to Showboat and Rodney](https://simonwillison.net/2026/Feb/10/showboat-and-rodney/). [Showboat](https://github.com/simonw/showboat/blob/d531261b8faf0c388b02c7891d50f1f47c3e2b52/README.md) can record executable demonstrations. [Rodney](https://github.com/simonw/rodney/blob/a842432246f39775ccb14f0de72565b2c216b5b6/README.md) adds browser control. The useful habit is making a claim cheap for someone else to check. A reviewer should still inspect the commands and decide whether the demonstration covers the reported failure.

## Build a review artifact

1. Name the observable claim, exact revision, environment and public or synthetic input. Keep the original reproduction separate from the regression test.
2. Record the operation that exercises the user interface. Capture the actual output or a redacted screenshot, the expected result and a nearby negative case.
3. Start from clean state and repeat. Mark values that naturally vary, such as elapsed time. A reviewer should be able to explain any difference.
4. Review all recorded commands before rerunning a demonstration. Restrict it to the stated environment. Regenerate stale evidence after a revision change.

## Exercise

For a CLI demonstration run these commands separately. The first deliberately returns exit 1. The second returns exit 0.

```sh
python3 examples/replay/replay.py last
python3 examples/replay/replay.py scoped
```

Show the interleaved result and a valid equal-quantity shipment. Include enough surrounding output to identify the consumer. A screenshot of a green summary cannot explain what input was exercised. For a web feature, revisit the page after reload to distinguish a durable write from a temporary success banner.

**Keep or revert.** Keep a demonstration if a fresh reviewer can reproduce the issue and tell a broken candidate from a correct one. If it relies on an existing login, a hidden record or a local cache, improve the setup first.

[Browser verification](../agents/browser-verifier.md) · [PR evidence](../skills/ad-deliver/references/pr-evidence.md)
