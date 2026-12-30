# Research plan

[Argument](README.md) · [Scale decision](derivations/early-matrix-work.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does the dependency graph itself force a saving from dispatch on quantizer labels? The [strip decision](derivations/mixing-strip-requests.md) used a line of sliding windows.
- **Known.** [An exact local program](history/V1.md#v1-076), [tag dispatch](history/V2.md#v2-226) and [cold delivery](history/V5.md#v5-054) now give one complete comparison. The fragile assumption is the geometry of which inputs can set more than one label.
- **Next.** Separate the graph of accessible inputs from the graph of allowed pairs. Seek an exact criterion for when a controller can always find compatible work. Test it on a branching family and a counterexample to prediction from pair edges alone.
- **Stop.** A constructive graph criterion or an explicit limitation of the reduction. Do not start another port refinement or run network sweeps.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Ten local issues are exact. | Program selection. |
| [V2 · Unity](ASSESSMENT.md#v2) | Dispatch can recover issues. | General graph support. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Grouped rank predictions hold. | Check numerical quality. |
| [V4 · Originality](ASSESSMENT.md#v4) | Two ranks miss byte grouping. | Wider codes. |
| [V5 · Application](ASSESSMENT.md#v5) | Prefix hits price banks. | Transfer to other graphs. |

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
