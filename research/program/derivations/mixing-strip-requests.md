# Can mixing requests change what fits in a byte?

**Series.** [Representation](../SERIES.md#representation)

**Status.** A [direct-sum bound](../../results.md#when-output-sharing-cannot-replace-input-mixing)
separates joint decoding from joint input features at fixed precision.
A [finite schedule](../../applications.md#serving-two-strips-through-the-sink)
retains the gain on independent requests. [Dense service](../../applications.md#dynamic-scales-on-a-dense-conditioned-image)
includes the shared image, local quantization and final rounding.

**Basis.** [Output tests](../../../notes/core/the-cost-of-reconstructing-only-part-of-a-spatial-response.pdf) ·
[Load law](../../../notes/core/the-exact-exchange-budget-at-minimum-matrix-work.pdf) ·
[Operand determinant](../../../notes/core/a-byte-limit-on-arithmetic-minima-across-batched-strips.pdf) ·
[Excess cost](../../../notes/core/extra-products-under-bounded-matrix-operands.pdf) ·
[Byte construction](../../../notes/core/when-two-requests-fit-a-byte-program-that-one-cannot.pdf)

**Limit.** For the base case, independent patches, same filter, integer input codes,
exact convolution, linear reconstruction with common directions.
Known weights require an access rule as described below. Changing
the code requirement or input graph changes the comparison.

## Which connection should the designer keep?

Start with the activation error permitted by the application.
For the [threshold result](../../results.md#when-activation-accuracy-forces-a-connection-before-multiplication)
let P be the window peak in integer units. Each reconstructed
activation must be within max(ρP, τ), with 1/7 ≤ ρ < 2/11.

| Contract | What a fixed local-field compiler can achieve |
|---|---|
| τ below four | Exactly ten per strip on average for fixed local programs, even if the scale controller sees the entire image. Access to another coded window before multiplication permits nine. |
| τ at least four | Nine suffice with local fields, a common step and vertically adjacent strips. A raw value of four can now become zero. |

To use this result, verify the reader, field visibility and weight
assumptions below. The proof combines [forced changes](../../results.md#when-overlapping-quantized-windows-act-as-independent-requests)
with [trained filter tests](../../results.md#how-many-trained-filters-can-replace-universal-tap-tests)
and a [direct sum](../../results.md#when-output-sharing-cannot-replace-input-mixing).
The [control](../../applications.md#trading-activation-error-for-access-to-a-second-window)
changes which activations may be lost. It does not show comparable
image quality or a timing improvement for a deployed network.

## What changes when scale labels can select the program?

The [dispatch theorem](../../results.md#how-scale-tags-can-replace-activation-access)
uses the ten-issue program or an equal-step pair of vertical neighbors.
At separation up to two, n rows in a column cost 10n − 2 floor(n/P)
in the worst case. P is 7, 5, 3 or 2 as the floor crosses 1, 2 and 4.
The [archived image](../../applications.md#a-scale-dispatcher-that-ties-on-the-archived-image)
ties the paired count because its vertical labels never change.
The stronger comparator can require 159,232 issues at the strictest
floor but only 152,960 at a floor of two. The original 154,874-tick
cold schedule proves an advantage against the first worst case alone.
[Loading weights on raw hits](../../applications.md#supplying-weights-on-raw-reuse-ticks)
reduces that schedule to 152,618 with half addresses.

## Which alternatives are being compared?

Consider a pair of disjoint 3 by 6 patches of 128-channel activations.
Each requests a horizontal run of four outputs of the same 3 by 3
convolution. Each ordinary issue reads 256 activation bytes and returns
128 signed 32-bit sums. Fix the coded inputs before choosing how to
execute them. Scales may differ between patches if each scale applies
to a whole patch and is restored after the inverse.

| Decision | Consequence |
|---|---|
| Execute one patch at a time | Exactly ten issues each. Three different interpolation grids fit the whole signed four-bit domain. |
| Fill individual slots from different requests without mixing their features | Exactly 20 per pair on average even with all pairs decoded together. This includes cancellation using issues whose directions touch only one request. |
| Take differences between requests before multiplication | Eighteen issues attain the joint minimum. Every product slot is used. |
| Allow both peaks to reach seven | Admit when the transformed differences fit. A rejection requires an exact alternative. |
| Require peak 14 on the full integer box | The byte obstruction survives mixing at the real minimum. With bounded linear activations and universal taps even a sublinear excess cannot suffice in the single-channel model. |

The first and third rows compare fixed programs for the same domain.
A different program per value or a compiler free to dispatch on more
information is a different competitor. The [ten-issue construction](../../results.md#the-exact-cost-of-a-local-convolution-strip)
makes the lower bound tight.

## Where the local compiler saves two issues

A single grid assigns three tap rows to each of six points. Each
whole return fits two rows, so this takes twelve issues. Keep zero
and infinity on all rows, but change the four remaining points by row.
Each interior point now occurs twice and needs just one issue. The
two endpoints each take two issues. On the third row the endpoint
activation would have coefficients 4, −17, 4. Use twice as many
products there to fit the byte and keep both contributions in one
return. The [certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/154e2117df55680a52c4da9c38de6ffda292e3a3/reports/statistics/2026-12-30-local-strip/README.md)
checks all direct coefficients. The exact local count applies to
the strict error regime above because this program uses only the
window's own codes. It does not depend on other scale decisions.

## Why this is possible

An ordinary returned scalar has one direction in the final spatial
outputs. At minimum arithmetic, each direction on one strip forces
an interpolation point. A full two-product issue per input channel
requires nine distinct points. Integer activation features dual to
that basis must separate all the omitted point directions. The
determinant of selected feature rows prices them even if the
compiler mixes channels. Using both endpoint ranks forces a
coefficient sum at least 23. Peak six permits 21.

With a pair of requests six points suffice. At each point two sums
carry private contributions and one is read by both requests.
Input differences cancel the unwanted terms exactly. The largest
activation coefficient sum is 20. The largest transformed weight
magnitude at tap peak seven is 49. The inverse uses an exact final
division by 24. This explains the value of the joint basis even
when a single request has enough work to use the whole input port.

## Why an entire batch cannot hide the penalty

The [projection proof](../../results.md#when-output-sharing-cannot-replace-input-mixing)
first removes shared directions without losing any individual input
variation. Every removed dimension costs an issue. At saturation
an obstructed request needs at least two independent directions
shared with other requests. With only one such line its products
could be regrouped into a whole number of issues on that line,
contradicting the single-strip determinant. Each relation can pay
for at most two of the required component dimensions. This gives
one extra issue per strip. The argument permits real weight forms
and only needs the activation obstruction.

## Does the distinction survive a dense image?

[Yes for a specified graph](../../applications.md#a-dense-image-and-one-late-conditioning-byte).
Each sliding strip has its own activation step. To isolate one
window, force the other windows to use a scale hiding a change
of one fine integer value. Steps four and eight hide complementary
changes. A late broadcast byte can expose each unit-tap output
using the two ties next to zero. The [criterion](../../results.md#when-overlapping-quantized-windows-act-as-independent-requests)
permits arbitrary local nonlinear fields and visible local scales.
Its decoder cannot change with the whole map. The [full path](../../applications.md#dynamic-scales-on-a-dense-conditioned-image)
adds 31 ticks per cold run at two converted sites per tick. The
benefit depends on this throughput under the stated reread policy.

## What carries over to known filters?

The [archived rank evidence](../../results.md#shared-port-without-channel-quotas)
covers all input channels in ten decoder banks. With features confined
to one channel, separate right inverses turn the actual output channels
into a formal tap basis. The compiler can specialize to the trained
values and reassign slots. The issue separation still holds for the
specified task. This says nothing about the frequency of independent
strip requests in those models. A dense rectangle can have a better
[retiling alternative](spatial-decision.md).

The [stronger grouped test](../../applications.md#specializing-the-program-to-trained-weights)
allows a fixed partition into consecutive groups of up to fourteen
channels for each bank, or a common input program over any nine
banks with all channels. It includes the conditioned image reader.
Without either restriction a free weight-specific field generator
can compute the entire answer and send its digits in eight issues.
A cost comparison must account for such work.

## What should the controller compute?

[Short-Dot](../../../literature/papers/2017-dutta-short-dot.md)
already gives the static upper bound after interpolation. There is
an [exact converse](../../results.md#when-three-short-products-fit-the-resident-weights)
if the same weight rows must serve two arbitrary integer requests
at one point. Test each vertical row for a common sum or difference
polarity across channels. On a symmetric port it takes two flags
per row. On a full signed port also check which sign fits at 128.
Two passing rows with the same polarity are necessary and sufficient.
[Repeat a panel](../../applications.md#changing-the-decoder-while-keeping-the-weights)
when this fails. Recoding the weights changes the problem.

## Does the gain survive delivery?

For independent strips supplied in request order at peak six,
the [finite schedule](../../applications.md#serving-two-strips-through-the-sink)
takes 18N + 7,387 ticks for N pairs. At 8,192 pairs the budget for
additional serial costs is strictly below 8,997 ticks. Exact outputs
need 17 bits under fixed scalar coding. The issue separation would
be hidden by a 32-bit store on the same sink. This design joins the
two arms before reconstruction. It assumes one common vector block
can distribute the shared sum to the two inverse lanes.

## How to decide whether to deploy it

1. Check what the next reader observes. A tolerance can invalidate an
   exact lower bound.
2. Check the original operand range and whether the compiler can
   change the batch basis. Do not rank programs by the real product
   count alone.
3. At signed four-bit input, test the differences before narrowing.
   Retain the output from each accepted patch at its own scale.
4. Price delivery. In the explicit balanced construction the two
   readers need seven independent scalar transfers per output channel.
   The four transfers at optimal real arithmetic cannot be assumed
   for that construction.
5. Require a common schedule for operand gathering, conversion,
   weight residency, communication and the inverse. If their cost
   consumes the issue advantage, keep the mathematical distinction
   and withdraw the latency recommendation.
