# Turn a source into a testable decision

Use one record per disputed behavior. A link to a moving homepage is a discovery aid. Pin an edition, tag or commit for any claim that determines implementation.

| Field | Worked example |
| --- | --- |
| Decision | Can a parser silently ignore missing snapshots? |
| Scope | Python 3.10 or newer, built-in zip, finite event and result lists |
| Source | [Python 3.10 library reference](https://docs.python.org/3.10/library/functions.html#zip) |
| Prediction | Default pairing ends early. Strict pairing reports different lengths when consumed. |
| Positive control | One event and one snapshot produce one pair. |
| Counterexample | Two events and one snapshot must fail the strict check. |
| Limit | Equal lengths say nothing about order or correctness of the values. |
| Recheck | Minimum interpreter changes or a streaming parser replaces this code. |

Run in an isolated interpreter. The deliberate mismatch must reach the exception handler.

```sh
python3 - <<'PY'
events = ["A", "B"]
print(list(zip(events, [8, 7], strict=True)))
print(list(zip(events, [8])))
try:
    list(zip(events, [8], strict=True))
except ValueError:
    print("incomplete history detected")
else:
    raise RuntimeError("short history was accepted")
PY
```

A one-time answer can stop here. For repeated use, keep the mismatch as a regression fixture. A skill is justified when future work still needs a judgment call, such as choosing which two data streams must align.
