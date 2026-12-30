# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does broadcasting one operand change the number of observable output vectors?
- **Known.** [The frozen RGB test](../applications.md#the-independent-rgb-test) reached only 56.5% of the bound that allows independent input recoding. It did not establish the exclusion.
- **Next.** Derive a joint upper bound for fixed public weights with arbitrary shared input recoding. Apply it to the same recorded answer count. Compare independent inputs, spare output columns and an ordinary six-return schedule.
- **Stop.** Keep the original result intact. No other weights, thresholds, graphs or numerical runs. Reassess the series after the derivation.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Precision and prefix state trade off. | Bound downstream utility. |
| [V2 · Unity](ASSESSMENT.md#v2) | Shared reception can change the test. | Bound broadcast capacity. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Trained independent test misses. | Price the physical coupling. |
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
