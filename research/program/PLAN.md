# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). At a join, can a program without the future scale match a schedule that already knows it?
- **Known.** [Through the classifier](../results.md#a-cold-path-through-the-classifier) the cold control can be optimal. Close that hardware case. Retain the [four conversions](../results.md#one-early-issue-for-four-scales) and [arithmetic check](../applications.md#mobile-scale).
- **Next.** Separate what a late branch reveals from the operands it still must supply. Derive when no schedule benefits from revealing the scale early, even with resident weights.
- **Stop.** A constructed example alone does not establish a design choice. Require a general criterion and a counterexample to its extension.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Ordinary execution can be optimal. | Derive the complementary case. |
| [V2 · Unity](ASSESSMENT.md#v2) | Prediction, issue and refill have separate laws. | Test transfer. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A frozen projection matches the logits. | Test service independently. |
| [V4 · Originality](ASSESSMENT.md#v4) | Local ranks give simultaneous bit rates. | Challenge the issue model. |
| [V5 · Application](ASSESSMENT.md#v5) | One active store dilutes a gain. | Validate the bottleneck. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
