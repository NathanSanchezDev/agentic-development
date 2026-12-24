# 05 · Architecture and CI

[Guide](../README.md) / [Previous · Orchestration](04-orchestration.md)

Tan’s most useful architectural example concerns an Electron interface. Work intended for another process could reach the renderer through imports. A slow interaction was visible to the user, but the earliest place to catch the mistake was the dependency graph. See [Tan, 40:27](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2427s) and [Tan, 41:37](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2497s).

Her team used a set of conventions called Dune to constrain how features fit together. She describes grouping related code in one directory and making the easiest path through the code follow the preferred design. See [Tan, 42:24](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2544s) and [Tan, 43:39](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2619s).

## Translate a review comment into a check

Consider the feedback “Don’t update stock from the queue handler.” A future agent has to infer which files count as handlers and what constitutes an update. A small interface can remove much of the ambiguity.

```go
type ShipmentApplier interface {
    Apply(ctx context.Context, shipment Shipment) (Outcome, error)
}
```

In this illustrative Go design, the handler decodes the envelope, validates its shape and invokes `Apply`. The service owns the meaning of a duplicate. The persistence layer implements the atomic operation. Give the handler only the capability it uses. An architectural test checks that the handler cannot reach the database adapter through either direct imports or an intermediate convenience package.

| Recurring mistake | Where to catch it | What can still go wrong |
| --- | --- | --- |
| Handler imports storage code | Package dependency check | An allowed interface may expose too much |
| Same event changes state twice | Transition tests with retries | Concurrent workers may still race |
| Two workers accept the same delivery | Integration test against the real storage engine | The test may miss an unusual interleaving |
| A new payload breaks older consumers | Compatibility checks against retained versions | A shared field can change business meaning |
| A UI interaction becomes slow | Repeatable workload and timing budget | The workload may omit slower devices |
| A change bypasses a required check | Protected merge policy and independent review | A faulty check can still pass |

## Where the replay lab stops

An in-memory set can remember events during one process lifetime. Restart the process and its memory disappears. Run two independent workers and each may accept the first copy it sees. Carrying the lab’s fix into production without considering those conditions would create false confidence.

For a service using a relational database, one candidate design is a durable receipt keyed by warehouse and event ID. The following is a design sketch for one database transaction.

1. Validate the shipment and begin a transaction.
2. Try to insert the receipt under a unique key. Use the storage engine’s atomic conflict handling. A separate read followed by an unguarded write leaves a race.
3. On conflict, compare the previously recorded payload with the current one. Return the prior outcome for an identical retry. Escalate inconsistent content according to an agreed policy.
4. For a new event, apply the inventory change and persist any intended outbound message in the same transaction. Roll back on a failed business check.
5. Commit before acknowledging the input. If acknowledgement is lost, redelivery should find the committed receipt.

A separate publisher can deliver committed outbound records. It might publish the same record again after a crash. Give each effect a stable identity and test how its consumer handles repeats. The database commit alone cannot guarantee that a remote system performed the effect once. See [PostgreSQL conflict handling](https://www.postgresql.org/docs/current/sql-insert.html) and [AWS guidance on transactional outboxes](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html).

A retention policy is part of this design. If receipts expire after seven days and operators can replay a month of history, an old delivery can change stock again. Either align retention with the supported replay window or isolate historical rebuilds from live effects.

## Test the boundaries with deliberate failures

| Point of failure | Required observation |
| --- | --- |
| Before the transaction commits | Neither the receipt nor the stock change survives |
| After commit, before acknowledgement | Redelivery returns the prior outcome without a second decrement |
| While two workers compete | One logical stock change, one committed receipt |
| After publish, before recording completion | The downstream consumer handles a repeated effect safely |
| After a worker restarts | The durable record still prevents a duplicate |

Use a real test database for transaction behavior. A mock can confirm the order of calls while missing an isolation problem. Even a clean Go race detector run covers executed memory accesses in a process. It cannot prove the correctness of two services exchanging messages. See the [Go race detector guide](https://go.dev/doc/articles/race_detector).

## Choose constraints with a reason

Tan discusses local bans on React effects and code comments at [Tan, 38:17](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2297s) and [Tan, 39:03](https://www.youtube.com/watch?v=XALMxKMRFS8&t=2343s). Copying those choices across unrelated projects would discard useful information. A comment explaining why a receipt must outlive the replay window can prevent an expensive mistake.

Use a required check when the prohibited behavior is precise and the failure message can point to a repair. Use a design review when a trade-off depends on business context. If an exception is necessary, document its owner, scope and review date. The aim is to make repeated mistakes cheaper to catch while preserving room for engineering judgment.

[Next · Delivery, cost and risk →](06-delivery.md)
