# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a shared dyadic record use minimum storage and minimum reads for each matrix request at the same time?
- **Known.** [Early tags](history/V2.md#v2-232) can shorten one request. [Pooling](history/V2.md#v2-233) prices storage across many. Its cost tokens are not physical bit assignments.
- **Next.** Allow arbitrary scalar encoders and fixed independently gated bit planes. Compare minimum probes for direct and coarser consumers with a constructive layout and the earlier five-bit record.
- **Stop.** A realizable choice under a priced port, or withdrawal if an ordinary encoding reaches the same bound. No claim about traffic under a wide unconditional read.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Column labels price a late peak. | Restricted alphabets. |
| [V2 · Unity](ASSESSMENT.md#v2) | The storage pool changes placement. | Physical reads. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A late peak exceeds the byte budget. | Peak delivery. |
| [V4 · Originality](ASSESSMENT.md#v4) | One-bit margin retains the exponent. | Read access. |
| [V5 · Application](ASSESSMENT.md#v5) | Overlapping scales share fields. | Gated reads. |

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
