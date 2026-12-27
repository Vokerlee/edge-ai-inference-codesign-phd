# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Is there an independently justified workload for the exact residual comparison?
- **Known.** [The same graph](../applications.md#cold-residual-finish) links a final receiver, a projection bound and a cold finish. The mask inequality permits limited overlap. A dense frame can escape.
- **Next.** Compare the workload obligations with a real request and quantization contract before investing in an implementation. Include the strongest compiler-only alternative.
- **Stop.** Do not select a convenient mask, threshold or batch size. Without independent support retain the conditional method and withdraw the deployment claim.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Cold finish beats a class bound. | Broaden routing. |
| [V2 · Unity](ASSESSMENT.md#v2) | Final codes can identify an affine map. | Relax exact ties. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Transfer holds on new weights. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Trained byte ranks exclude minimal grids. | Price nonminimal maps. |
| [V5 · Application](ASSESSMENT.md#v5) | Cold residual path fits. | Establish request geometry. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
