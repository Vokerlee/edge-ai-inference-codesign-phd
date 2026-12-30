# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a matrix implementation keep the direct error bound and preserve zero on independently scaled groups?
- **Known.** [Replay discrepancy](history/V1.md#v1-082) can be cancelled by adding a vector. [Alignment](history/V2.md#v2-234) makes independent shifts useful. A fixed shift underprices the correction.
- **Next.** Determine what the receiver needs for mixed shifts. Compare an ordinary arithmetic path to transporting extra activation bits. Account for zero and the information already held.
- **Stop.** A necessary cost and a realizable alternative or a counterexample to the proposed substitution. Then return to the overall choice.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Column balance prices replay. | Exact zero. |
| [V2 · Unity](ASSESSMENT.md#v2) | Alignment width sets observation range. | Approximation. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Site scales improve model fidelity. | Alignment cost. |
| [V4 · Originality](ASSESSMENT.md#v4) | One-bit margin retains the exponent. | Read access. |
| [V5 · Application](ASSESSMENT.md#v5) | Two scalar layouts suffice. | Physical service. |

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
