# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does a one-pass storage requirement survive when the network exposes only the next matrix product?
- **Known.** [Centred reductions](history/V1.md#v1-079) have different costs. [Bit assembly](history/V4.md#v4-043) overturned a prior hardware recommendation. Assuming a visible intermediate can do the same.
- **Next.** Analyse a matrix after normalization, with the statistic hidden. Allow a compiler to choose the order and fuse the entire operation. Seek an exact distinction that survives a meaningful competing implementation.
- **Stop.** A bound on the actual output under a stated contract, or a construction that removes the separation. Keep normalization alternatives numerically distinct.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Centred functions set storage order. | Fused projection. |
| [V2 · Unity](ASSESSMENT.md#v2) | Graph moments price sparse returns. | Hidden statistics. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Whole-layer grouping reverses a choice. | Measured quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Bit packing ties arbitrary pair codes. | Other cuts. |
| [V5 · Application](ASSESSMENT.md#v5) | Order prices return storage. | Input and output constraints. |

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
