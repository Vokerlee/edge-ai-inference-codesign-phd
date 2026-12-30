# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can an ordinary program erase the [joint advantage](derivations/mixing-strip-requests.md) by packing products from many requests and decoding them together, without mixing activations before multiplication?
- **Known.** Every separate strip needs at least ten issues. Every fixed pair without joint activation features misses the 18-issue minimum. [Cold service](../applications.md#serving-two-strips-through-the-sink) needs less than 19 per pair at scale. Missing the minimum by a single issue across an unrestricted batch would be insufficient.
- **Next.** Seek an extensive lower bound or an amortizing construction for independent requests. Allow cancellation via private outputs and unused slots. Identify the weakest extra restriction if the general statement fails.
- **Stop.** Compare a proved rate with the complete cost. Do not infer the batch result by multiplying a bound that constrains the grouping.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Bytes can force linear excess. | Price joint decoding. |
| [V2 · Unity](ASSESSMENT.md#v2) | Joint inputs change attainable work. | Price links and time. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Scale fit predicted, quality missed. | Compare final quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Known code, exact signed test. | Price the implementation. |
| [V5 · Application](ASSESSMENT.md#v5) | Two cold paths work. | Establish practical demand. |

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
