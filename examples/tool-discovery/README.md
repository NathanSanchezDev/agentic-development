# Ask a smaller question first

A user says the last-ID consumer loses inventory. The first question is where the balances diverge. Run from the repository root with Python 3.10+. The [catalog](catalog.py) uses the same five synthetic cases as the [replay](../replay/README.md). It is a local demonstration of tool selection. It speaks no network protocol.

```sh
python3 -B examples/tool-discovery/catalog.py list
python3 -B examples/tool-discovery/catalog.py describe first_difference
python3 -B examples/tool-discovery/catalog.py call first_difference '{"case":"interleaved","mode":"last"}'
```

The list gives two names and their purposes. Only the second command returns the allowed inputs. The call reports three steps, with the first mismatch at step three. West should have seven units and has five. The output omits the event identities. To explain why the balance diverged, request the history for that case.

```sh
python3 -B examples/tool-discovery/catalog.py describe history
python3 -B examples/tool-discovery/catalog.py call history '{"case":"interleaved","mode":"last"}'
python3 -B examples/tool-discovery/catalog.py call first_difference '{"case":"interleaved","mode":"scoped"}'
```

A, B, A explains the loss. The scoped control returns `first` equal to `null`. Exit 0 indicates an accepted query even when it finds a discrepancy. An empty case also has no discrepancy, so read the step count.

## Try an invalid request

```sh
python3 -B examples/tool-discovery/catalog.py call first_difference '{"case":"interleaved","mode":"last","publish":true}'
```

Expect exit 2 and no data on stdout. Extra fields fail validation before replay. This exercise has no publication function. A network service also needs [server-side authorization](../../mcp/README.md).

## Decide which tool to offer

Compare a request for the first wrong balance with a request to explain the cause. Record how often the agent needs both responses. If nearly every caller asks for the history, the narrow first call may add a round trip without saving work. Repeat the comparison with a long history before generalizing.
