---
name: ad-explain
description: "Teach a system from evidence, clarify terminology, simplify a previous reply, write technical docs or create a change briefing from a defined window."
---

# Explain

Choose the requested audience and output before writing. Preserve the difference between reported experience, reproduced observations and a recommendation. For technical claims, use the revision under discussion. Avoid exposing workspace-specific details in public copy.

## in-your-own-words

**Restate the goal.** Name the beneficiary, their task, the observable outcome and one important exclusion. Mark only assumptions that change the solution. A request to restate ends with that description.

Separate the symptom from the proposed mechanism. For “cache orders so search feels instant,” restate the need to see current orders quickly and identify freshness as an open constraint. Preserve any hard requirement the user actually supplied.

## bro

**Simplify.** Start with what happened and what the reader can do next. Replace a specialist term with an example. Retain the caveat that would change the reader’s choice. Compare the rewrite with the prior answer for missing quantities or altered certainty.

Rewrite the preceding answer in its original scope. For example, “We tried 121 delivery sequences. Stock stayed correct in all of them. We haven’t tested two workers writing at once.” Keep numbers and uncertainty attached to the same claim.

## teach

**Teach one path.** Follow one input from the caller to its observable output. Name the component at each new boundary. Introduce one diagram only where branching or timing changes the explanation. Separate historical evidence from an interpretation of today’s trade-offs. End with a small change the learner can predict and verify.

Choose the one prediction a learner should make. Walk A, A first. Then insert B and pause before the last A. Show how the remembered ID changes and ask which stock value survives. Verify with a trace. Explain only the extra state that changes the answer. Introduce history with a source when it helps explain the design.

## reframe

**Find precise terms.** List competing terms, identify a distinguishing property and test it against the provided example. For instance, distinguish redelivery from an intentionally revised event. Verify any external definition you cite. Rewrite the problem in the most accurate vocabulary and give the plain-language equivalent.

Rank terms by the decisions they change. Borrow a comparison from another domain, such as a ledger reversal versus a message retry. Test same amount with different IDs, same ID with a revised payload and same ID in another tenant. Reject words that collapse cases with different consequences. Rewrite the brief using the chosen term and name the unresolved policy.

## ketchup

**Catch up.** Choose the requested interval or last relevant user checkpoint. Verify the diff, runs and outstanding approvals against the current workspace. Report the user-visible change, evidence, remaining decision and next safe action. Distinguish local edits from published changes. Avoid importing unrelated chat history.

Pin start and end to concrete events. Compare the starting artifact with the one a user can actually reach. Group by outcome and remove abandoned attempts unless they explain a live risk. For each remaining claim attach the best current evidence. Surface reversals and outstanding owner decisions before chronology. Keep sensitive details out of a shareable brief.

## ketchup-video

**Storyboard or render.** Use only authorized, redacted captures and measured results. Draft a short sequence of goal, before, change, after and open question. Write subtitles and allow reading time per shot. If video is requested and an appropriate renderer exists, render and inspect duration, readability and transitions. Otherwise return a labeled storyboard with missing inputs and no claim of video output.

Map each claim to an approved capture, measurement or clearly labeled illustration. Keep the same input visible through the before and after. Time captions to the actual recording. Check transitions and subtitle bounds in the final aspect ratio. Inspect first, last and change frames on mute, then play with audio and verify that each claim lands on the matching observation. Replace an unreadable shot with a crop of the relevant evidence.

## technical-writing

**Write for the task.** Choose one reader task. Give prerequisites and expected output for procedures, a worked example for tutorials, exact defaults and error cases for reference, or a decision and its alternatives for explanation. Validate commands in a disposable environment where possible. Verify links and distinguish illustrative output from captured results.

Choose a single page type and move competing goals to linked pages. Use the product’s exact names for controls. Write one actor and condition per step and distinguish defaults from requirements. For restore, have a clean reader locate the restored item and identify what to do when it is missing. Check success and failure instructions on the documented version.

## unslop

**Edit for specificity.** Cut repeated setup and unsupported superlatives. Replace vague mechanisms with the actual caller, decision and effect. Keep the writer’s voice. Compare every identifier, version, number, qualifier and citation to the source after editing.

Mark claims with their evidence before cutting. Use one name for each component. Replace vague credit with the actual source or remove it. Read the result aloud for repeated openings. Check that the subject, denominator, time window, negation and degree of confidence still match. Reject edits that turn an observation into a promise.

Adapted from [pstack by Lauren Tan (@poteto)](https://github.com/cursor/plugins/blob/200f83121db39557df1aaed3bd11738d6b4f2eff/pstack/README.md). [MIT notice](../agentic-dev/LICENSE.pstack)
