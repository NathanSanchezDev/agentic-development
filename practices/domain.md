# Establish shared domain terms before implementation

Use when two reasonable interpretations of the request would produce different data, interfaces or migration rules.

## What changed for Matt Pocock

[Pocock’s engineering skills](https://github.com/mattpocock/skills) describe a recurring failure. Agents had to rediscover a project’s vocabulary in each session. His [design interview](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/grill-with-docs/SKILL.md) pairs questions with durable terminology and decision records. The [retrospective](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/retro/SKILL.md) offers a way to inspect the session afterward. The underlying idea of a shared domain language comes from Eric Evans’ work on domain-driven design.

## Make one ambiguity executable

Suppose the product owner says “ignore duplicates.” Inspect the consumer, schema and examples before asking questions. Record only the distinctions that change an implementation.

| Term | Working definition | Counterexample |
| --- | --- | --- |
| Shipment | One business action identified by warehouse and shipment ID | Two parcels with equal quantities may both be valid |
| Delivery | An attempt to transmit that action | Another attempt after a timeout need not be a second shipment |
| Replay | An ordered sequence evaluated from a known starting state | A restart midway through receipt storage needs a separate model |

Ask the owner about exceptional states the code cannot resolve. If the same ID arrives with changed units, should the service reject a conflict, apply a correction or ignore it? Capture the decision, alternatives, affected API and a check. Leave it open until the owner decides.

## Exercise

Run `python3 examples/replay/replay.py compare`. Explain why the interleaved and scoped IDs rows need different controls. In a fresh session, supply only the glossary and a previously unseen example. Ask which events change stock. A good answer handles independent warehouses and identifies the changed-quantity case as unresolved.

**Keep or revert.** Retain a definition when it improves a named decision. Link to the schema or test that enforces it. Remove obsolete aliases after a migration. Keep raw meeting notes out of routine agent context.

[Plan a migration](../skills/ad-build/references/multi-phase-plan.md) · [Trial record](../evaluations/improvement.md)
