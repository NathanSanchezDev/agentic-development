# Where would you spend an afternoon on performance?

Three operations appear in a [synthetic window](operations.json) with the same collection policy. Before running the exercise, choose the largest contributor to total observed span time. Then choose the slowest operation on average.

```sh
python3 -B examples/traces/rank.py
```

| Operation | Calls | Mean duration | Total duration |
| --- | ---: | ---: | ---: |
| load_receipt | 12,000 | 3 ms | 36 s |
| lookup_warehouse | 1,600 | 8 ms | 12.8 s |
| render_report | 12 | 500 ms | 6 s |

The receipt lookup accounts for the most observed work. The report has the highest mean duration. A 10% reduction in receipt time saves 3.6 seconds of aggregate span time in this sample. Halving report time saves three seconds. Neither calculation gives a latency percentile or a CPU saving.

## Try to disprove the recommendation

Suppose the reports block an interactive request while the receipt reads happen concurrently in background workers. Now decide whether to optimize resource use or the user’s wait. Request a trace showing dependencies, the distribution of request durations, query counts and the business outcome. No aggregate here can show the slowest individual event.

Review the [ranking function](rank.py). It rejects missing counts and duplicate groups. It cannot tell whether a sampling rate, time window or release changed. Establish those facts before comparing two real windows.

[Scott Cooper’s workflow and a read-only investigation plan](../../practices/traces.md)
