# Write an environment profile

Use this template to extend the handbook to another stack, such as a mainframe batch job, an on-premises message broker or a mobile app tested only on managed devices. Start with a recurring failure and the real observation surface. A product name by itself rarely tells the agent enough.

## Fill this in locally

| Field | Worked example for a desktop support team |
| --- | --- |
| User-visible failure | Reopening a search panel makes one click trigger two requests |
| Supported scope | WinForms on .NET Framework 4.8, x86 build, existing project format |
| Approved evidence | Synthetic lookup ID, anonymized instance labels and request counts |
| Authority | Internal assistant can read selected files. An operator runs the signed client. No write access to the service. |
| Baseline | On one fresh panel a click emits one request. After the second binding it emits two. |
| Competing explanations | A duplicate handler, two panel instances or a retry in the service client |
| Discriminating check | Count callbacks and outbound attempts for the same action before changing anything |
| Nearby control | Two intentional clicks should still produce two independent requests |
| Missing proof | The agent cannot open the Visual Studio designer or run the deployed client |
| Stop rule | Stop before a live data change or an unverifiable version assumption |
| Recovery | Revert the event ownership change and rerun the same fixture |
| Maintenance trigger | Revisit when the control library, runner or navigation pattern changes |

The numbers are examples. Replace them with observations from the target environment. Keep private project details in the approved project. Only synthetic examples belong in this public repository.

## A prompt that works without automatic tool access

> Read the applicable project instructions. Identify the runtime, allowed evidence and actions you can actually perform. Search the handbook for the most relevant environment module. Explain which part applies and which part does not. Give two competing causes, the smallest separating test, a control and a rollback. Label each conclusion observed, inferred or blocked. Make no changes during this assessment.

## Turn a local lesson into a module

1. Scope one environment-specific constraint. Link existing general [playbooks](../playbooks/README.md) instead of copying them.
2. Cite an authoritative technical reference. If a talk inspired the approach, distinguish the speaker’s account from the local experiment.
3. Include a safe entry, known failure, legitimate control, expected output, cleanup and a fallback when the preferred tool is unavailable.
4. Decide whether the durable result belongs in setup instructions, an executable check, a tool contract or an operator procedure. Use the [improvement record](../evaluations/improvement.md) to test that choice.
5. When contributing here, add a short page under `environments/`, link it from the [directory](README.md), add the phrases developers actually search for and test retrieval. Rebuild [the index](../integrations/handbook-search.md#refresh-the-catalog).

A profile is ready when a new engineer can name the next safe check and tell what the result would leave unproven.
