# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Can the minimum side memory and the minimum late work be reached by the same program?
- **Known.** [The memory law](../results.md#memory-after-early-products) allows all late channels. [The period test](../results.md#period-and-deadline-at-a-join) permits a larger record. The ternary case attains both.
- **Next.** Price a hard cap on corrected coordinates and check the BF16 input grid explicitly. Seek a matching code and a lower bound against all legal linear decoders.
- **Stop.** A logical count alone cannot establish that the corrections fit the matrix lanes.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Early work has an exact residual price. | Price the late work. |
| [V2 · Unity](ASSESSMENT.md#v2) | Missing channels and unknown scales have distinct prices. | Test shared resources. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Projection and join match direct arithmetic. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Locality and native range hold together. | Check register assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Period and latency differ. | Validate the bottleneck. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
