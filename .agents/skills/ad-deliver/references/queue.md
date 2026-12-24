# Inspect readiness offline

Use [queue_check.py](../scripts/queue_check.py) with a snapshot prepared from trusted forge observations. The shorter names below stand for immutable revisions.

```json
{
  "base":"root",
  "items":[
    {"pr":1,"base":"root","head":"h1","ci_head":"h1","review_base":"root","review_head":"h1","checks_passed":true,"approved":true,"conflict_free":true},
    {"pr":2,"base":"h1","head":"h2","ci_head":"h2","review_base":"h1","review_head":"old","checks_passed":true,"approved":true,"conflict_free":true}
  ]
}
```

Save as `queue.json` and run `python3 .agents/skills/ad-deliver/scripts/queue_check.py stack < queue.json`. The second review is stale. A dependent third item would be blocked. In `independent` mode every item should target the supplied root. An unrelated failure need not block the other items.

Exit 0 means no local inconsistency was detected. Exit 1 means at least one item needs attention. Exit 2 means invalid structure. An absent revision cannot be treated as passing evidence. The helper trusts the source of the observations, and never vouches for their authenticity. Recheck live policy, current head, current base, required reviewers and actual authorization before acting.
