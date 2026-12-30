# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). When can an already available branch of the graph replace storage for another branch?
- **Known.** [Value witnesses](history/V3.md#v3-046) close the packet count for most routes but require independent inputs. [Port deadlines](history/V2.md#v2-241) price full words. Neither assumption is automatic when the same activation produces both operands.
- **Next.** Retain the common source constraint. Bound what a second projection still needs after the first has been delivered. Identify which part additional multiplication can avoid and which part needs information even with unlimited arithmetic. Test the conclusion against an ordinary compiler schedule.
- **Stop.** A resource law or a specific obstruction for a reusable graph class. No new attention trace until it alters the design decision.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | One channel per witness suffices. | Shared source. |
| [V2 · Unity](ASSESSMENT.md#v2) | Tight prefixes constrain codes. | Sibling reuse. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Packet bounds close on 10366 routes. | Reachability. |
| [V4 · Originality](ASSESSMENT.md#v4) | Joint GRU distance has flat regions. | Trained use. |
| [V5 · Application](ASSESSMENT.md#v5) | Order can force a carry. | Score timing. |

## From a fixed issue count to a device choice

Keep the 32-issue comparison as a reference at the original width.
For each candidate geometry derive its own paired deadline and
ordinary competitor. Test the first channel or storage boundary
where the decision could reverse. If retuning the ordinary tile
closes the gap, withdraw the need for the extra capability there.
Keep the fixed-width theorem within its original scope.

## Transfer after a negative result

Use [the same design rule](RESEARCH.md#derive-a-replacement-after-a-rejection)
to decide which assumption failed, what can change in software and
what hardware capability would still be needed. Preserve the rejected
case. Test a new design on an independently justified contract.
A second example is useful when it tests a prediction of the method.

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
