# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does a local replacement keep the same worst error after multiple uses of an activation meet?
- **Known.** [Scale reach](history/V2.md#v2-234), [tie control](history/V1.md#v1-082) and [side information](history/V5.md#v5-058) price one matrix boundary. Marginal bounds miss dependence between branches.
- **Next.** Derive a joint error comparison for a family of graph continuations. Test the necessity of a side bit at the common receiver and the limits of extending the result through a nonlinear operation.
- **Stop.** A transfer condition and a counterexample that actually change the device decision. No independent layer sweep.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Column balance prices replay. | Exact zero. |
| [V2 · Unity](ASSESSMENT.md#v2) | Scale choice depends on the cut. | Branch interaction. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Site scales improve model fidelity. | Alignment cost. |
| [V4 · Originality](ASSESSMENT.md#v4) | One-bit margin retains the exponent. | Read access. |
| [V5 · Application](ASSESSMENT.md#v5) | Alignment replaces correction tags. | Joint outputs. |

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
