# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a retained input survive the cost of changing weight panels?
- **Known.** [A group price](../results.md#joint-support-of-a-matrix-issue) gives a proportional excess for a common broadcast. [One strip](../applications.md#reusing-one-strip-on-half-the-columns) restores saturation with 24 retained bytes for a single site.
- **Next.** Derive the trade between panel lifetime, stored activations and read service. Compare the same matrix budget with retiled ordinary service and independent delivery. Distinguish array issues from a complete schedule.
- **Stop.** A priced feasible region or a competing schedule that withdraws the retention argument. Do not equate constructed masks with evidence of a deployed gain.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Pair overlaps can miss an issue gap. | Transfer to trained operators. |
| [V2 · Unity](ASSESSMENT.md#v2) | Pair witnesses can disagree. | Preserve one common schedule. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Swin2SR excludes complete pairs. | Full rate with irregular service is open. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact service differs from block rates. | Test joint alternatives. |
| [V5 · Application](ASSESSMENT.md#v5) | Retained inputs restore issue rate. | Charge lifetime and service. |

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
