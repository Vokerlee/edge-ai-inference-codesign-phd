# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a shared input port supply a compact filter and regenerate transformed weights soon enough to beat the stronger [tag dispatcher](../applications.md#a-scale-dispatcher-that-ties-on-the-archived-image)?
- **Known.** At an error floor from two up to four the worst count of the two-program local competitor falls to 152,960. A [cold image](../applications.md#dynamic-scales-on-a-dense-conditioned-image) with pretransformed weights takes 154,874 model ticks. Its previous argument no longer suffices.
- **Next.** Derive when extra weight arithmetic can replace preload traffic. Account for the first read, concurrent banks, live storage, last result and the closest alternative using the same ports.
- **Stop.** A verified crossing or a specific bottleneck. Return to the combined design decision. No claim about unconstrained adaptive programs or real device time.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Ten local issues are exact. | Program selection. |
| [V2 · Unity](ASSESSMENT.md#v2) | Dispatch can recover issues. | Broader choices. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Grouped rank predictions hold. | Check numerical quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Two ranks miss byte grouping. | Wider codes. |
| [V5 · Application](ASSESSMENT.md#v5) | Cold setup can reverse a proof. | Price weight preparation. |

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
