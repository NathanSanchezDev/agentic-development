# Check trial contamination and missing runs

A better score can come from seeing an answer key. Reconcile every assigned pair before looking at the clean subset. Use the [audit script](../scripts/trial_audit.py) for an explicitly assigned treatment. Use the [paired scorer](pairs.md) for simple outcomes or a different minimum.

## Keep a leaked win in the denominator

Save as trials.json and run `python3 -B skills/ad-eval/scripts/trial_audit.py < trials.json` from the project root.

```json
{
  "plan": [
    {"case": "retry/1", "critical": true},
    {"case": "retry/2", "critical": true},
    {"case": "retry/3", "critical": true}
  ],
  "runs": [
    {"case": "retry/1", "base": "fail", "candidate": "pass", "loaded": true, "leak": false},
    {"case": "retry/2", "base": "fail", "candidate": "pass", "loaded": true, "leak": true}
  ]
}
```

Three assigned pairs produced two apparent wins. Only one pair is clean. The second saw forbidden evidence and the third is missing. The decision is incomplete. Re-run affected pairs as new assignments and retain this record.

## Grade exposure and outcomes separately

Give every repeat its own case ID. Freeze the plan before trials. Keep the original plan and receipts outside candidate reach. The script trusts the supplied observations.

- Use pass, fail or unknown per arm. Keep a known critical failure even if the other arm timed out. Omit the row only if no run was observed.
- Set loaded from evidence that the assigned treatment was accessed. Set leak for any forbidden read by either arm, including the control reading the treatment. Use null for an unknown receipt. Access alone cannot show whether instructions were followed. Check the artifact against the original rubric.
- Exit 2 denotes malformed input. Exit 1 covers a critical failure, incomplete evidence or fewer than one net win. Exit 0 means eligible for human review only. Check every regression, compare against the preregistered threshold and run held-out cases separately. Use a separate activation test for requests that should never trigger the skill.

Adapted from [Lauren Tan’s evaluation playbook](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/poteto-mode/playbooks/eval.md). [MIT notice](../../agentic-dev/LICENSE.pstack)
