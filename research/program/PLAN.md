# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a possible latency benefit survive the throughput and storage requirements of an online graph?
- **Known.** [The compiler](../applications.md#ordered-projection-registers) attains the [read bound](../results.md#two-reads-for-ordered-quantizers). [Cold service](../results.md#a-cold-path-through-the-classifier) can hide it.
- **Next.** Give the strongest ordinary program the same repeated arrivals, legal early work and deadline. Derive when a different register interface changes feasibility.
- **Stop.** A shorter isolated tail cannot compensate for missing the period. Drop the design if ordinary execution always suffices.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Ordinary execution can be optimal. | Derive the complementary case. |
| [V2 · Unity](ASSESSMENT.md#v2) | Missing channels and unknown scales have distinct prices. | Test shared resources. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Projection and join match direct arithmetic. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Locality and native range hold together. | Check register assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | One active store dilutes a gain. | Validate the bottleneck. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
