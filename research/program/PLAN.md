# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Does the exact tiling obstruction occur on trained projections and does removing it help the consumer?
- **Known.** [Two chunks](../applications.md#when-two-reduction-chunks-stop-fitting) can fail at intermediate group sizes despite arbitrary input placement. [Output support](../results.md#the-price-of-mixing-stationary-matrix-results) depends on decoder access. A structural gap alone cannot justify a device.
- **Next.** On the two retained TinyViT value matrices, check rank, observed shift patterns and downstream error against independent per-chunk scales with free static pairing. Freeze the prediction before checking. Count matrix input capacity separately from issue time.
- **Stop.** A missing pair limits the application to a domain guarantee. Reject an accuracy argument if the ordinary control ties or wins. Keep the general theorem either way.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Two-scale tiling is exact. | Establish practical reach. |
| [V2 · Unity](ASSESSMENT.md#v2) | Routing and scale count interact. | Check consumer impact. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The RGB prediction missed. | Test scale routing. |
| [V4 · Originality](ASSESSMENT.md#v4) | Four joint returns can replace six. | Check transfer. |
| [V5 · Application](ASSESSMENT.md#v5) | Graph cuts can price two scales. | Validate full service. |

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
