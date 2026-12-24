# Read an existing trace

[ad-investigate](../SKILL.md) · [Lauren Tan’s upstream playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/trace-forensics.md)

## Frame

Keep the capture immutable. Identify format, time units, sampling interval, build, clock domain and missing spans. Use a compatible local parser. Do not upload private traces or start a replacement recording.

## Inspect

For a CPU profile, distinguish self samples from cumulative samples. For distributed traces, order parent and child spans, account for concurrency and find the critical path. Never sum overlapping child durations as elapsed time.

## Act

Map a dominant frame or gap back to the captured revision. Compare like-for-like traces when supplied. A gap can indicate missing instrumentation. Give the next observation that would distinguish it from waiting.

## Reduce a fixed capture

Identify format, build, sampling interval, clock units, dropped records and symbol source. Keep the original immutable. Materialize a local table of event ID, parent, thread, start, end and frame or use the native reader. Verify row counts and duration against the header before ranking anything. Save the query and a few redacted rows.

Group self time separately from inclusive time. Merge overlapping waits before subtracting from wall time. Follow the longest causal chain across asynchronous boundaries. For a heap, use retained bytes and paths to roots. Resolve the hot frame against that build’s map. Compare like windows normalized per completed operation. Without symbols or a comparable capture, return the exact missing link and a hypothesis.

## Finish

Return the artifact reference, interval, reduction method, dominant cost and confidence. Preserve raw counts beside percentages. Mark single-capture conclusions provisional.
