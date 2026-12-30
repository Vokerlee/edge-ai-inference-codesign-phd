# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does [the width obstruction](../results.md#one-return-per-position) survive when only the clipped output within a code matters?
- **Known.** Free transforms still separate 64-channel spatial programs for exact dots. [Position-dependent alternatives](../results.md#position-dependent-affine-programs) under tolerance were tested on a single tile.
- **Next.** Seek a condition for all changes of spatial basis, allowing error across positions, channels and independent blocks. Price the joint response at the actual numerical receiver.
- **Stop.** A stable width obstruction or a feasible lower-rank competitor decides the case. A test of errors on another trace cannot decide the universal condition.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Tap ranks fix the one-return width. | Price shared coefficients. |
| [V2 · Unity](ASSESSMENT.md#v2) | Final codes can pin words. | Handle nonlinear alternatives. |
| [V3 · Prediction](ASSESSMENT.md#v3) | TinyViT preserves the quantized logits. | Establish service cost. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact service differs from block rates. | Test joint alternatives. |
| [V5 · Application](ASSESSMENT.md#v5) | Static pairs tie the guard. | Price routing and service. |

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
