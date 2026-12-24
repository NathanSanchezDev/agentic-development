# Matched evaluation records

Give [pairs.py](../scripts/pairs.py) a JSON array on stdin. Each key identifies one task, model, environment and repeat. Preserve the original task manifest separately. The helper checks submitted pairs and cannot detect a missing entire row without that manifest.

```json
[
  {"case":"retry/1","base":"fail","candidate":"pass","critical":true},
  {"case":"ordinary/1","base":"pass","candidate":"pass","critical":false}
]
```

`python3 .agents/skills/ad-eval/scripts/pairs.py --min-net-wins 1 < results.json`

Use pass, fail or unknown on each side. Pair missing results with unknown, including timeouts. Reported net wins subtract regressions from improvements. Treat any candidate failure on a critical case as a veto even when both failed. An unknown prevents promotion. Exit 0 means eligible for review, 1 means reject, hold or incomplete, 2 means malformed data.

Choose the minimum before observing results. This rule is an operational filter. It does not estimate statistical significance, account for tasks sharing a failure mode or decide that a model is safe. Inspect trial variance, cost per verified outcome and every failure separately. Keep the final holdout out of instruction tuning.
