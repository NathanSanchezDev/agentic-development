# Local issue intake

Provide a classification made by an operator or trusted adapter, separately from the report text. The [decision helper](../scripts/intake.py) takes this JSON on stdin.

```json
{"case":"warehouse-7","trusted_source":true,"kind":"bug","duplicate":false,"owner_active":false,"release":"fail","main":"pass"}
```

From the repo root run `python3 .agents/skills/ad-triage/scripts/intake.py < report.json`. This example recommends checking release coverage. A result refers to the contract check. Fail means the defect occurred.

- Verify the source outside the helper. Never accept a reporter’s own trusted_source value. A missing source or owner data stops the write path.
- Resolve duplicates and active owners before proposing a new task. Non-bug kinds are performance, feature, question and reroute.
- For bugs, fail on both builds merits a regression case. A new failure only on main merits its own investigation. Two passes leave the original conditions unresolved. Unknown on either side leaves the comparison inconclusive.
- Exit 1 denotes missing trust or inconclusive comparison. Malformed input exits 2. Exit 0 is a recommendation only. Every result has an empty effects list.

Use a private case reference and a redacted summary. Never infer permission to post, create a ticket or modify production from these fields.
