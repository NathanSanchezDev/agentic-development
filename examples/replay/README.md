# Replay lab · Can your verifier catch a plausible fix?

[Guide](../../README.md) / [Runtime verification](../../docs/02-verification.md) / [Architecture](../../docs/05-architecture.md)

A queue delivers shipments to a warehouse. Each event carries a warehouse, event ID and quantity. Retrying the same event should leave the balance unchanged. Different warehouses can reuse an ID. Use the five cases in [cases.json](cases.json) as an independent, human-readable answer key.

## Compare three implementations

Run these commands from the repository root with Python 3.10 or newer. The [Python program](replay.py) uses only the standard library.

```sh
python3 examples/replay/replay.py compare
```

| Case | Apply all | Remember last | Remember scoped IDs |
| --- | --- | --- | --- |
| adjacent | FAIL | PASS | PASS |
| interleaved | FAIL | FAIL | PASS |
| equal_units | PASS | PASS | PASS |
| scoped_ids | FAIL | FAIL | PASS |
| empty | PASS | PASS | PASS |

The comparison command is an illustration. It exits successfully when it prints the matrix. For an actual pass or fail result, choose one implementation.

```sh
python3 examples/replay/replay.py last
```

Expect exit status 1. Read the first mismatch for `interleaved`. The third delivery produces five units instead of seven. The adjacent case passed because the previous key still matched.

```sh
python3 examples/replay/replay.py scoped
```

Expect exit status 0. Every recorded step matches. To see how the code behaves without a duplicate check, use `all`, which should exit with status 1.

## Run the same fixtures with Go

With Go 1.18 or newer, run the standalone [Go test](replay_test.go) from the repository root. It implements the scoped strategy and checks each intermediate state. No module download is required.

```sh
(cd examples/replay && go test -v replay_test.go)
```

## Break the fix

In a scratch copy of the Python file, change `key = (warehouse, event_id)` to `key = event_id`. Predict the failing case before running `scoped` again.

The second delivery in `scoped_ids` should now fail. East starts with 12 and should fall to 9. Dropping the warehouse from the key suppresses a real shipment, leaving 12. Restore the key and rerun the suite. If your tests stay green after that edit, check that you ran the modified file and retained the cross-warehouse case.

## What passing means

The consumer processes a finite sequence in one process with a fresh initial state per case. Fixtures assume valid positive quantities and identical payloads for retries of the same scoped ID. They intentionally omit persistence, concurrent workers, corrections, external effects and crash recovery. [Chapter 5](../../docs/05-architecture.md) explains why these boundaries matter.

## Explore beyond the five fixtures

Run [the pilot](../../tools/pilot.py) from the repository root with `python3 tools/pilot.py --depth 5`. It sends 364 sequences through [the stream adapter](stream.py) and checks each stock transition. See [the model and its limits](../../.agents/skills/ad-verify/references/model.md).
