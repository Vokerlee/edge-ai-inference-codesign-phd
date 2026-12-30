# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can the same resident matrix serve every runtime scale pattern without splitting a reduction?
- **Known.** [The broadcast alternative](../applications.md#one-stream-for-the-rgb-columns) changes its weights with the public peaks. It can lose its appeal when many positions reuse the same weights. Per-input feasibility does not settle a fixed design.
- **Next.** Derive when a single weight preparation and a live integer recoding preserve all group contributions. Account for the activation path shared across a graph of readers, vector joins and reachable scale patterns. Compare ordinary integer scale folding and an independently adjusted weight panel.
- **Stop.** Require a general synthesis or separation with a constructive control. Do not extend the RGB example by counting more variants.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Exact control may change weights. | Derive the stationary case. |
| [V2 · Unity](ASSESSMENT.md#v2) | Shared inputs trade feeds for sums. | Include weight reuse. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Independent test missed. Broadcast separates. | Assess downstream utility. |
| [V4 · Originality](ASSESSMENT.md#v4) | Four joint returns can replace six. | Check transfer. |
| [V5 · Application](ASSESSMENT.md#v5) | Graph cuts can price two scales. | Validate full service. |

## From a fixed issue count to a device choice

Keep the 32-issue comparison as a reference at the original width.
For each candidate geometry derive its own paired deadline and
ordinary competitor. Test the first channel or storage boundary
where the decision could reverse. If retuning the ordinary tile
closes the gap, withdraw the need for the extra capability there.
Keep the fixed-width theorem within its original scope.

## Transfer after a negative result

Use [the same design rule](RESEARCH.md#derive-a-replacement-after-a-rejection)
to decide which assumption failed, what can change in software and
what hardware capability would still be needed. Preserve the rejected
case. Test a new design on an independently justified contract.
A second example is useful when it tests a prediction of the method.

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
