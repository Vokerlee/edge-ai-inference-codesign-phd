# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a priced range placement improve on an ordinary second pass under a real word width and local storage cap?
- **Known.** [The exact gate](history/V1.md#v1-080) requires live information. [Partial replay](history/V2.md#v2-231) can help, but reserves storage. [Bit packing](history/V4.md#v4-043) has already defeated an arithmetic argument.
- **Next.** Size a stream handler from the proof. Charge packed fields, addresses, updates, unused cells, tail reads and the competing histogram. Let the simpler controls retune their grouping.
- **Stop.** A realizable choice under a stated budget or a withdrawal if tighter packing or a better ordinary mapping matches it.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A binary gate can expose counts. | Actual inputs. |
| [V2 · Unity](ASSESSMENT.md#v2) | Replay trades local bits for reads. | Word costs. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Whole-layer grouping reverses a choice. | Measured quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | One-bit margin retains the exponent. | Read access. |
| [V5 · Application](ASSESSMENT.md#v5) | Order prices return storage. | Replay implementation. |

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
