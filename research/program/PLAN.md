# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). When do locally rounded matrix blocks preserve a normalized result for an unknown mixture?
- **Known.** [Receiver replay](../applications.md#choosing-the-normalization-target) favors local scales with exact alignment. The [exact global rule](../results.md#when-one-possible-maximum-step-changes-a-packet) pays for distinguishable responses even when the application can tolerate errors.
- **Next.** Separate within-block distortion and the cost of representing relative masses. Derive a sharp composition test and a hardware choice from the same graph.
- **Stop.** A generic triangle bound alone cannot select a format. Require matching witnesses or a separating decision under a finite budget.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The future maximum prices a packet. | Check useful precision. |
| [V2 · Unity](ASSESSMENT.md#v2) | Rounding can retain all values. | Compare other placements. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Exact packets lose numerically. | Predict an alternative. |
| [V4 · Originality](ASSESSMENT.md#v4) | Padding changes the optimal filter. | Determine the cost in bits. |
| [V5 · Application](ASSESSMENT.md#v5) | Denoiser limits grouped issue gains. | Test a fused receiver. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
