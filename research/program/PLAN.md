# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). When does exchange attain the arithmetic minimum and when can it only remove a necessary bound?
- **Known.** [Any subspace](../results.md#the-cost-of-reconstructing-only-part-of-a-spatial-response) can be priced after exchange. [Two adjacent output pairs](../applications.md#when-two-spatial-readers-share-results) admit a construction at the joint minimum. A cut inequality alone does not give a construction.
- **Next.** Derive an exact threshold at the arithmetic minimum for a family of readers with common inputs. Allow coded transfers and multiple requests. Compare the threshold with the output test and the change in work. Identify the obstruction to using the same reasoning on full rectangles.
- **Stop.** A sharp threshold or a counterexample changes the design method. Reassess the argument before attempting further local schedules. Keep real arithmetic separate from integer execution.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Free forms require routing. | Price a free inverse. |
| [V2 · Unity](ASSESSMENT.md#v2) | Compressed exchange has a price. | Test sufficiency. |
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
