# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Does the side-record requirement force a physical change when product words and argument traffic can be repacked?
- **Known.** [The memory step](../results.md#when-four-bits-cannot-meet-the-lane-budget) and [independent program](../applications.md#bf16-memory-step) separate 15 and 21 states. The latter saves a late issue in one deployment.
- **Next.** Compare complete live storage and simultaneous accesses. Let software use spare result bits and native layouts. Seek a real reason to change a chip or retain a compiler-only result.
- **Stop.** A logical field width or an isolated issue count cannot justify a physical extension.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late work forces a memory step. | Check physical storage. |
| [V2 · Unity](ASSESSMENT.md#v2) | Separate optima can conflict. | Test mixed outputs. |
| [V3 · Prediction](ASSESSMENT.md#v3) | BF16 step survived a converse audit. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Locality and native range hold together. | Check register assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Period and latency differ. | Validate the bottleneck. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
