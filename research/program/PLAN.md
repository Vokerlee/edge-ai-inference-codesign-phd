# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can the minimum-work exchange law actually be used at byte activation width?
- **Known.** [The continuous image](../applications.md#one-raster-through-the-last-scale) closes one fixed-panel service path. [Free forms](../results.md#the-cost-of-reconstructing-only-part-of-a-spatial-response) give a necessary route test. [Exact strip exchange](../results.md#the-exact-exchange-budget-at-minimum-matrix-work) is attainable over the reals but may require large input coefficients.
- **Next.** Derive a width test on the activation features themselves, allowing arbitrary interpolation points, row combinations and batches. Check which real minima survive finite operands before attaching any hardware recommendation.
- **Stop.** Preserve any failed construction. Do not treat failure at the minimum product count as failure of programs with extra products. A new measurement needs an independently motivated decision.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Output tests price routing. | Price finite activations. |
| [V2 · Unity](ASSESSMENT.md#v2) | Exact load and exchange law for strips. | Test byte feasibility. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Scale fit predicted, quality missed. | Compare final quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Two banks change the catalogue. | Check competing realizations. |
| [V5 · Application](ASSESSMENT.md#v5) | One raster meets the deadline. | Test compiler alternatives. |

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
