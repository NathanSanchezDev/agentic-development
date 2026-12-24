# Go service checks

Start at the module that owns the change. Read its go.mod, workspace, build tags and documented test entry point. Respect vendoring and approved dependency sources. A missing toolchain is a blocked check.

## Choose a failure to reproduce

| Failure | Experiment | What a pass leaves open |
| --- | --- | --- |
| Deadline leak | Cancel a request while an adapter blocks. Wait for its completion signal with a bounded timeout. | A different adapter may drop the context. |
| Concurrent replay | Release two workers against one disposable database using a barrier. Count committed effects per identity. | The Go race detector cannot prove transactional isolation. |
| Partial write | Fail between recording the receipt and updating stock. Restart with the same message. | The outbound publisher needs a separate failure test. |
| Rebalance | Stop the consumer after commit and before acknowledgement. Replay at the same key. | A partition reassignment may also reorder different keys. |
| Load spike | Bound queue depth and worker count. Record accepted, completed and rejected work. | A better median may hide a worse tail. |

## Run focused Go checks

For a Go module, adapt the package and test selector before running. Use `go test -count=1 ./...` on a suitably scoped module, `go test -race -count=1 ./...` where supported and `go vet ./...` for static checks. Inspect what each command actually selected. A race-enabled runtime distorts benchmark results.

## Measure resource use

For a benchmark run in an owning package, consider `go test -run '^$' -bench '^BenchmarkApply$' -benchmem -count=10` at both revisions. Check allocations, actual work per operation, data reset and the benchmark name. Capture CPU, heap or blocking profiles separately from timing. Protect identifiers in artifacts.

For existing infrastructure, keep a failing case using the public consumer boundary. Assert committed effects, emitted identities and what the caller can retry. Compare a distinct event with the same quantity, a second warehouse with the same event ID and a conflicting payload. Escalate the conflict policy if it is undefined.
