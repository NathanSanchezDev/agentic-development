# Feature map template

For each feature, describe how to get from the user’s words to an observable fact. Record the command’s working directory, test identity and the revision last exercised.

## Fill out the feature map

| Field | Example from this repository |
| --- | --- |
| Complaint | A shipment consumes inventory twice |
| Surface | Local sequential CLI simulator |
| Preflight | From the repository root confirm Python 3.10+ and examples/replay/cases.json |
| Entry | `python3 examples/replay/replay.py last` |
| Observable failure | interleaved step 3 returns 5 rather than 7 and the process exits 1 |
| Control | equal_units still applies both shipments |
| Candidate | `python3 examples/replay/replay.py scoped` exits 0 |
| Reset | Each command initializes a new store |
| Gaps | Persistence, concurrent workers and remote effects |

## Adapt the check to a service or UI

For a real service include a version readback and ownership check before driving it. Use a disposable tenant and sanitized fixture. For a UI record the route and stable accessible control. For a stream record the input partition, sequence and observation deadline. A timeout is a separate observation.

Generate a repo-specific skill only when requested. Include the exact driver, missing-precondition behavior, result format and how to remove only the resources created by that run. Ask a second operator or a clean session to reproduce one success and one failure. If unavailable, name the check still needed.

## Check the driver before trusting the map

Use one row per path, including paths that were impossible to drive. The following example uses synthetic evidence.

| Path | Source check | Live check | Decision |
| --- | --- | --- | --- |
| Select order | Route renamed | New route opens the expected order | Update map and retest from clean start |
| Submit order | Same control | Two callbacks after switching | Preserve the assertion and file a finding |
| Export receipt | Behind a flag | Feature unavailable | Leave last verified revision unchanged |
| Reopen saved order | No map entry | Untested | Add an entry and prove it before counting coverage |

For a new desktop driver, launch a disposable profile and read back its build and fixture ID. Drive the action using the same binding as the user. Record callback count and selected order. Reset, switch orders, repeat and then click twice intentionally. Capture the event log rather than inferring the count from a screenshot. After teardown verify the profile was released and the neighboring profile is unchanged. If the only available test raises an event in code, describe that boundary and leave physical input unverified.

Adapted from [Lauren Tan’s verification skill](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/skills/create-verification-skill/SKILL.md). [MIT notice](../../agentic-dev/LICENSE.pstack)
