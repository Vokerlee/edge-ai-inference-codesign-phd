# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Can the 15-to-21 step be reproduced independently on the BF16 grid with legal integer operands and output maps?
- **Known.** [The joint optimum](../results.md#when-four-bits-cannot-meet-the-lane-budget) changes at fixed work. [The memory law](../results.md#memory-after-early-products) allows all late channels.
- **Next.** Check the converse obstruction, both code paths and the separated-weight escape. Price the record together with the live partial products before recommending a physical change.
- **Stop.** One wrong output or cheaper legal program requires revisiting the proof. A successful arithmetic test cannot alone justify hardware.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late work forces a memory step. | Check physical storage. |
| [V2 · Unity](ASSESSMENT.md#v2) | Separate optima can conflict. | Test mixed outputs. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Projection and join match direct arithmetic. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Locality and native range hold together. | Check register assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Period and latency differ. | Validate the bottleneck. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
