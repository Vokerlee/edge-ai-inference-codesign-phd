# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Does the mask obstruction survive a scheduler free to retain and reorder output tiles independently?
- **Known.** [The visit bound](../results.md#from-scale-configurations-to-panel-visits) treats a whole projection as one panel. A 128-row slice of a 448-column matrix cannot have independent columns. Full-matrix rank alone does not price slice changes.
- **Next.** Replace full rank by local column independence in the assignment proof. Test a sufficient certificate on the stored value weights, with no new model. Compare a free slice schedule and the restricted whole-panel schedule.
- **Stop.** Preserve any failed certificate. A bound for shared input preparation across tiles cannot exclude separate programs per output tile. Return to the cumulative assessment before proceeding.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A family gives a compatibility law. | Remove full rank. |
| [V2 · Unity](ASSESSMENT.md#v2) | Reference weights price relaxation. | Check nonlinear readers. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Scale fit predicted, quality missed. | Compare final quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Two banks change the catalogue. | Price service. |
| [V5 · Application](ASSESSMENT.md#v5) | Visits depend on storage. | Allow independent tiles. |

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
