# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Does the joint certificate save retained bits after packing, and what happens to stereo disparity?
- **Known.** [Delayed sensitivity](history/V1.md#v1-083) motivates [a coupled GRU bound](history/V4.md#v4-045). It is exact for free shifts at one step. The final disparity is a different target.
- **Next.** On a fixed pretrained stereo decoder and data with ground truth, compare the joint rule to separate bounds and ordinary fixed widths. Include all recurrent uses, metadata, unchanged reset and the smaller raw context.
- **Stop.** Retain only the claim supported at the tested cut and output. No tolerance selection using the resulting disparity.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Moving sensitivity survives fusion. | Trained domain. |
| [V2 · Unity](ASSESSMENT.md#v2) | A shared interface prices joins. | Fusion freedom. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A new cut arises in stereo. | Task-level control. |
| [V4 · Originality](ASSESSMENT.md#v4) | Joint GRU distance has flat regions. | Trained use. |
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
