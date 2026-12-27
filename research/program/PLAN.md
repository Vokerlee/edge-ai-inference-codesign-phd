# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can a shared value statistic change the best accuracy possible at the same matrix precision?
- **Known.** [The capped row](../results.md#normalized-products-with-bounded-integer-rows) limits every encoder that exposes only one normalized integer product. Multiple queries reuse the same value matrix.
- **Next.** Price one shared reduction. Compare against all single-product encoders, identify any classical lattice step and charge both accumulation paths.
- **Stop.** A tighter approximation with an unpriced extra product cannot support an architectural choice. Require a strict distinction and specify the graph condition.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The future maximum prices a packet. | Check useful precision. |
| [V2 · Unity](ASSESSMENT.md#v2) | Signed shapes set scale precision. | Price the integer shape. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Exact packets lose numerically. | Predict an alternative. |
| [V4 · Originality](ASSESSMENT.md#v4) | Variable sums beat fixed types. | Price a side statistic. |
| [V5 · Application](ASSESSMENT.md#v5) | Denoiser limits grouped issue gains. | Test a fused receiver. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
