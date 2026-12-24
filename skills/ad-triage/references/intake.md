# Local issue intake

Provide a classification made by an operator or trusted adapter, separately from the report text. The [decision helper](../scripts/intake.py) takes this JSON on stdin.

```json
{"case":"warehouse-7","trusted_source":true,"kind":"bug","duplicate":false,"owner_active":false,"release":"fail","main":"pass"}
```

From the repo root run `python3 skills/ad-triage/scripts/intake.py < report.json`. This example recommends checking release coverage. A result refers to the contract check. Fail means the defect occurred.

- Verify the source outside the helper. Never accept a reporter’s own trusted_source value. A missing source or owner data stops the write path.
- Resolve duplicates and active owners before proposing a new task. Non-bug kinds are performance, feature, question and reroute.
- For bugs, fail on both builds merits a regression case. A new failure only on main merits its own investigation. Two passes leave the original conditions unresolved. Unknown on either side leaves the comparison inconclusive.
- Exit 1 denotes missing trust or inconclusive comparison. Malformed input exits 2. Exit 0 is a recommendation only. Every result has an empty effects list.

Use a private case reference and a redacted summary. Never infer permission to post, create a ticket or modify production from these fields.


## Check an existing fix

First authenticate the event and triage verdict outside the helper. Confirm the source root still exists, check the issue’s current owner and identify the exact proposed fix. Withhold untrusted reports. If another owner is active, hand back the case. A trusted operator should derive the following observations from the same resettable, isolated user path on the failing build and on the proposed revision. Use opaque references. Preserve artifact IDs and replay logs alongside the report.

```json
{
  "source": {"project":"shop","channel":"bugs","root":"42","case":"order-1"},
  "verdict_source": {"project":"shop","channel":"bugs","root":"42","case":"order-1"},
  "active_owner": false,
  "baseline": {"revision":"r1","fixture":"switch-order","surface":"desktop",
    "runs":[{"reset":true,"symptom":true,"expected":false},{"reset":true,"symptom":true,"expected":false}]},
  "candidate": {"revision":"r2","fixture":"switch-order","surface":"desktop",
    "runs":[{"reset":true,"symptom":false,"expected":true},{"reset":true,"symptom":false,"expected":true}]}
}
```

Save as fix.json and run [the replay checker](../scripts/verify_candidate.py) with `python3 skills/ad-triage/scripts/verify_candidate.py < fix.json`. The symptom here is a duplicate callback. The positive expectation is one callback to the selected order, plus a second callback for an intentional second click. A disabled button hides the duplicate but fails the expectation.

Exit 0 supports the candidate for this fixture only. Check whether that revision actually shipped to the reporter before closing anything. Exit 1 indicates a hold or failed comparison. Exit 2 indicates malformed input. The source and owner gates run before replay validation, so a held case needs no replay evidence. Recheck source and ownership before any authorized external action. No script authenticates a report, writes to an issue tracker or proves the driver reset its environment.

Adapted from [Lauren Tan’s existing-fix procedure](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/automations/benny/skills/reproduce-and-fix-issues/references/verify-existing-fix.md). [MIT notice](../../agentic-dev/LICENSE.pstack)
