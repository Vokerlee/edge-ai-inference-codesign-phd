# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Can a bit-plane matrix product use fewer resources than a table of independently stored window entries?
- **Known.** [Exact window law](history/V1.md#v1-089) requires freely assignable positions. [Early masks](history/V2.md#v2-243) can beat fixed coding. [T-MAC](../../literature/papers/2024-wei-t-mac.md) shares signed sums between entries.
- **Next.** Price arbitrary early control for a live sign vector acting on resident integer columns. Compare table symmetry, streaming raw operands, a partial sum and full feedback. Account for weight reuse and source bandwidth.
- **Stop.** A sharp result or explicit failure of the independent-window premise. Then reassess which architecture decision matters.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Exact local selection. | Shared entries. |
| [V2 · Unity](ASSESSMENT.md#v2) | Early control gives a rate. | Tied inputs. |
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
