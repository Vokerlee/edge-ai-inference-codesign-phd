# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). When does a fused nonlinear receiver replace matrix traffic with a large live state?
- **Known.** [SD 1.5](../applications.md#grouped-rows-in-a-latent-denoiser) limits row grouping. Its score products nearly saturate the return bound only if every score crosses. A fused array need not expose those scores.
- **Next.** Price the surviving response after normalization and integer rounding. Compare exact online rescaling, delayed rounding, retained inputs and replays under a common target.
- **Stop.** A bound that assumes the full score matrix survives fusion cannot justify hardware. Require a realizable continuation and identify when early rounding changes the answer.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Releases price a second result. | Check the physical path. |
| [V2 · Unity](ASSESSMENT.md#v2) | Release time changes filter rank costs. | Price padded issues. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Paired programs pass, Wan excluded. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Padding changes the optimal filter. | Determine the cost in bits. |
| [V5 · Application](ASSESSMENT.md#v5) | Denoiser limits grouped issue gains. | Test a fused receiver. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
