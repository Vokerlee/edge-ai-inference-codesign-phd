# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Can the accepted output codes constrain a common matrix interface even when a compiler chooses different affine rows at each spatial position?
- **Known.** [One code of slack](../applications.md#tolerance-at-the-residual-output) forces full rank somewhere on all ten banks for stationary filters. A separate inverse at each position can destroy the common issue directions.
- **Next.** Derive a direct condition on the whole program after eliminating an issue direction. Test whether a discarded input direction must violate at least one final reader. Compare against keeping the stationarity restriction.
- **Stop.** A bound must cover every allowed program in its declared class. A stationary witness alone is insufficient. Preserve the [dense tie](../results.md#ordinary-dense-blocks) and separate issue counts from elapsed time.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Isolated patches separate, dense blocks can tie. | Price service or relax routing. |
| [V2 · Unity](ASSESSMENT.md#v2) | Final tolerance can force rank. | Allow nonstationary programs. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Slack test passes on reused weights. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Trained byte ranks exclude minimal grids. | Compare shared-direction constructions. |
| [V5 · Application](ASSESSMENT.md#v5) | Coarse blocks fail the mask test. | Justify deployment. |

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
