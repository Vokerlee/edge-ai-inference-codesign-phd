# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Can equality only at a nonlinear graph output force the exact matrix operator?
- **Known.** [The dense certificate](../results.md#dense-filtering-widths) assumes exact integer spatial responses. A quantizing receiver could hide discrepancies.
- **Next.** Derive an operator test from actual rounding cells, including an input-dependent skip and a saturating receiver. Check for an explicit escape if boundaries cannot be reached.
- **Stop.** A sufficient condition that fails does not establish a cheaper algorithm. Avoid generalizing exact code equality to perceptual quality.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Spatial directions separate issue counts. | Test the entire path. |
| [V2 · Unity](ASSESSMENT.md#v2) | Late sums change exact width. | Test an actual inverse. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Paired path meets a modeled interval. | Test independent transfer. |
| [V4 · Originality](ASSESSMENT.md#v4) | Trained byte ranks exclude minimal grids. | Price nonminimal maps. |
| [V5 · Application](ASSESSMENT.md#v5) | Trained filters separate formats. | Price a common schedule. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
