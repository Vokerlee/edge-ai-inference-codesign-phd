# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can the array return exactly the unresolved information to a later consumer instead of sending every score as a full word?
- **Known.** [Fusing normalization](../results.md#when-rounded-attention-must-keep-the-entire-value-prefix) can retain all values under final-maximum rounding. [The denoiser](../applications.md#grouped-rows-in-a-latent-denoiser) exposes a narrow head with many score outputs.
- **Next.** Compare an immediate message with seeing the final maximum first. Include legal query-key witnesses, packet headers and a constructive route.
- **Stop.** A transfer bound without the actual observer or an unpacker is insufficient. Test bypass by replay and local fusion before an architectural claim.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Releases price a second result. | Check the physical path. |
| [V2 · Unity](ASSESSMENT.md#v2) | Rounding can retain all values. | Compare other placements. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Paired programs pass, Wan excluded. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Padding changes the optimal filter. | Determine the cost in bits. |
| [V5 · Application](ASSESSMENT.md#v5) | Denoiser limits grouped issue gains. | Test a fused receiver. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
