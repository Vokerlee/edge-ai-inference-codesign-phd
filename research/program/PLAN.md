# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Does exact binary compression preserve a useful activation range on a trained convolution where ordinary independent words would fail?
- **Known.** [The carry law](../results.md#binary-returns-for-an-integer-winograd-inverse) separates legal signed four-bit inputs. [The narrow attention test](../applications.md#shared-value-sum-and-signed-partials) warns against selecting a path by worst-case precision alone.
- **Next.** Freeze filters and controls. Verify the finite theorem independently. Use the actual weight norms to compare guaranteed input ranges at matched arithmetic, including odd reduction and im2col.
- **Stop.** If the ordinary words suffice, retain only the conditional result. No search for favorable panels. A benefit in range still needs a scheduling argument.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A shared sum beats isolated returns. | Test a complete path. |
| [V2 · Unity](ASSESSMENT.md#v2) | Late sums change exact width. | Test an actual inverse. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Narrow fixed units lose on transfer. | Validate a full path. |
| [V4 · Originality](ASSESSMENT.md#v4) | Joint inverse bits are sharp. | Compare odd reduction. |
| [V5 · Application](ASSESSMENT.md#v5) | Denoiser limits grouped issue gains. | Test a fused receiver. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
