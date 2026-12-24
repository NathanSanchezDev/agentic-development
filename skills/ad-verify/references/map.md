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
