# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does a specified numerical budget force cross-window mixing, or can a better scale policy avoid it at the same issue count?
- **Known.** [Dense delivery](../applications.md#dynamic-scales-on-a-dense-conditioned-image) works under a specified quantizer. [Fixed banks](../applications.md#specializing-the-program-to-trained-weights) meet both rank predictions. Neither result prevents the compiler from choosing different scales when the graph permits it.
- **Next.** Let the scale policy inspect the full image and choose any permitted step with fixed nearest-even rounding. Identify inputs forcing specific steps and seek a matching local program when the numerical budget is relaxed. Include overlapping vertical neighbors as a control.
- **Stop.** State a boundary only with an attainable alternative. Keep a fixed output contract distinct from a class of allowed activation errors.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Shared output has a limit. | More flexible control. |
| [V2 · Unity](ASSESSMENT.md#v2) | Fixed scales admit separation. | Free the policy. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Grouped rank predictions hold. | Check numerical quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Static code is known. | Compare the proof scope. |
| [V5 · Application](ASSESSMENT.md#v5) | Known weights can qualify. | Numerical policy. |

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
