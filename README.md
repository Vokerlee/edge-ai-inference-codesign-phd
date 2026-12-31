# Edge AI Inference Co-Design PhD

**[Dissertation map](research/program/README.md)** · [Current question and plan](research/program/PLAN.md) · [Findings and limits](research/program/SYNTHESIS.md)

Start with the plan. To see the current decision from a checkout, run
`python3 research/navigate.py`. Open the [research protocol](research/program/RESEARCH.md)
to choose the next question or the [storage protocol](research/program/STORAGE.md)
to record an answer.

### What survives a change of compiler plan?

A capability is justified only after testing how the compiler could
serve the same consumers without it. Begin with the required result,
when it is needed and what is known before each irreversible choice.

| Decision | Bound | Application |
|---|---|---|
| Can a different transform remove an issue? | [Retiling](research/program/history/V1.md#v1-054) | [Winograd delivery](research/program/history/V5.md#v5-060) |
| What must stay near the matrix path? | [Intervals](research/program/history/V1.md#v1-090) | [Banks and traffic](research/program/history/V5.md#v5-063) |
| Does knowing the next digit help? | [Ordered service](research/program/history/V2.md#v2-248) | [From tolerance to connections](research/results.md#from-an-activation-error-budget-to-a-lane-graph) |

<details>
<summary>Derivations and competing compiler choices</summary>

[An interval test](research/results.md#when-every-interval-bound-can-be-met-by-one-matrix-stream)
chooses what to keep next to the matrix unit. A
[departure schedule](research/results.md#a-joint-minimum-for-return-traffic-and-retained-sums) minimizes traffic, subject to [private access](research/applications.md#one-fewer-word-without-a-wider-update). A
[banked inverse](research/applications.md#trading-private-accesses-for-result-traffic) checks the total cost.
Compare programs that serve the same future consumers. A
[late mask](research/results.md#an-exact-packet-count-for-late-masked-products)
can price a whole activation packet even with arbitrary coding.
[Control](research/results.md#how-early-mask-information-replaces-value-coding) changes that floor for [windows](research/results.md#how-early-addresses-change-the-price-of-a-matrix-reduction) and [bit planes](research/results.md#how-many-early-bits-remove-a-matrix-direction).
Check [shared activations](research/results.md#the-exact-return-cost-of-a-shared-activation)
and [replay](research/results.md#when-adaptive-replay-cannot-save-a-register)
before pricing [carry](research/results.md#the-state-price-of-a-truncated-activation-across-a-matrix-join)
or [output timing](research/applications.md#moving-one-bit-to-the-first-visit).
Price [early use](research/applications.md#one-early-flag-can-replace-a-refinement-store) against [codes](research/applications.md#using-a-quantizer-guarantee-for-early-control), [release](research/applications.md#a-bit-saved-by-delaying-a-column) and [correction](research/applications.md#pricing-a-vector-correction-at-the-join).
[Map sharing](research/applications.md#who-owns-the-high-activation-plane),
[rounded branches](research/results.md#when-one-rounded-branch-can-replace-another)
and [compiler recoding](research/results.md#when-reusing-a-rounded-pair-changes-the-answer)
change the alternatives. For a convolution test both
[retiling](research/results.md#a-linear-penalty-for-local-convolution-fields)
and [complete service](research/results.md#a-cold-service-bound-for-a-shifted-column).

[Branch errors](research/results.md#when-activation-errors-meet-again) can reinforce or cancel. [Moving sensitivity](research/results.md#the-memory-cost-of-moving-sensitivity) prices delayed outputs. [Stereo updates](research/applications.md#retained-context-for-a-stereo-update) separate [reuse](research/applications.md#retention-across-repeated-updates) and [feedback](research/results.md#signed-feedback-and-the-precision-of-a-retained-record).

[Column multiplicities](research/results.md#column-multiplicities-and-one-pass-activation-quantization)
can set the memory cost when a peak selects the quantization step.
[Early information](research/applications.md#two-bits-after-the-maximum)
can shorten a broadcast without shortening the reduction.
[Pooling](research/applications.md#one-stencil-and-two-memory-organizations) changes placement and [selective reads](research/applications.md#choosing-a-read-layout-for-overlapping-scales) change the preferred record.
[Scale reach](research/results.md#the-reach-of-a-shared-activation-scale) and [column balance](research/results.md#activation-replay-and-matrix-discrepancy) suggest [two matrix interfaces](research/applications.md#one-binary-choice-per-group).
[A mean computed by the graph](research/results.md#the-storage-cost-of-a-centre-computed-by-the-graph)
can force a distribution of codes to survive a reduction.
[The centred matrix image](research/results.md#storage-after-fusing-normalization-with-an-arbitrary-projection)
determines whether the cost still matters after fusion.
[One output bit](research/applications.md#one-output-bit-at-two-thresholds)
can preserve it even with adaptive reads. [A decision margin](research/results.md#how-a-decision-margin-prices-one-pass-normalization)
changes the memory law. [Partial replay](research/applications.md#high-field-placement-and-a-replay-budget)
can replace retained state within the [input capacity](research/applications.md#one-contrast-bit-per-plane).
[Late inputs](research/results.md#when-a-sum-of-rectifiers-requires-every-matrix-response)
can make a single final sum require every branch. The [position of
an encoder](research/applications.md#encoding-before-or-after-the-return-store)
then determines which storage reductions are possible.
Moving the cut to a [matrix input](research/results.md#which-matrix-panels-can-be-compressed-before-a-rectified-sum)
can make a one-code bias change the port requirement.
[Ordinary bit assembly](research/applications.md#ordinary-bit-assembly-at-the-projection-cut)
removes this distinction if raw fields are available.

</details>

### When does accuracy require a connection before multiplication?

[One decision from requirement to delivery](research/program/derivations/mixing-strip-requests.md)
links a [sharp error boundary](research/results.md#when-activation-accuracy-forces-a-connection-before-multiplication)
and [the best fixed local program](research/results.md#the-exact-cost-of-a-local-convolution-strip)
to [trained filter checks](research/applications.md#specializing-the-program-to-trained-weights)
and a [complete image schedule](research/applications.md#dynamic-scales-on-a-dense-conditioned-image).
A [scale dispatcher](research/applications.md#a-scale-dispatcher-that-ties-on-the-archived-image)
can tie on the archived input. [Early raw reuse](research/applications.md#supplying-weights-on-raw-reuse-ticks)
changes which weight store meets the worst-case deadline.
A [shared return](research/results.md#when-one-accumulator-beats-every-disjoint-pairing)
can force [wider fields](research/results.md#the-activation-width-needed-to-benefit-from-shared-returns).
On a [whole layer](research/results.md#when-a-whole-layer-beats-the-projection-grid)
a simpler pairing can win. [Visit order](research/applications.md#trading-return-storage-for-a-new-site-order)
then determines the live storage needed for full sharing.
A different [raster decision](research/program/derivations/spatial-decision.md)
asks whether to split returned sums. [A masked projection](research/applications.md#a-masked-addition-before-a-projection)
shows why equal multiplication counts can require different returns.

### When does a change of activation scale cost another matrix issue?

[The two-scale tiling law](research/results.md#the-exact-tiling-cost-of-two-changing-activation-scales)
shows why intermediate group sizes can exhaust a fixed input width.
The comparison already allows channel reordering and duplication.
[Trained weights](research/applications.md#four-moving-groups-in-a-value-projection)
confirm the capacity prediction. They also show why this is insufficient
to justify a hardware change. [The relaxed optimum](research/results.md#the-price-of-relaxing-a-tiled-projection)
selects channels to coarsen or omit. [Accumulator or panels](research/applications.md#one-integer-word-or-another-resident-panel)
compares a boundary change with more resident weights. The
[same addition path](research/results.md#two-spatial-residues-through-one-ordinary-adder)
can also deliver two separate spatial residues. Pairing affects its width.
[Extra recoding](research/results.md#when-recoding-cannot-replace-the-last-bit)
can save one bit while leaving a strict lower bound.
[Mask compatibility](research/results.md#how-many-weight-configurations-serve-changing-activation-groups)
sets the minimum number of prepared choices. [Panel visits](research/results.md#from-scale-configurations-to-panel-visits)
depend on how many answers can wait and which [output tiles](research/results.md#when-output-tiles-can-share-a-scale-obstruction)
share prepared inputs.

[The stationary test](research/results.md#stationary-matrix-weights-under-live-activation-scales)
uses dependencies between columns to decide whether changing activation
scales forces more returned sums. For a two-panel family, 64 additional
input connections substitute for 64 copies or 64 results. A signed
[vector update](research/applications.md#one-signed-addition-per-shared-coordinate)
can remove the need for a hardware change. At sufficient width,
[exchanging input groups](research/applications.md#exchange-the-streams-before-the-product)
can replace dense recovery.

### What must pass between two matrix halves?

[The next operation](research/results.md#exchange-before-a-quantized-return)
can decide whether two reductions need no exchange, one bit
or one bit in each direction. Even two one-bit comparisons
can require different links when one threshold arrives late.
The proof gives a narrow interface proposal and a competing
schedule when latency can increase.
[Sharing an activation](research/results.md#one-layout-for-several-projections)
can make three projections incompatible even when every pair fits.
The graph determines how many input swaps replace a programmable
return. Earlier information can remove both costs.
[The TinyViT test](research/applications.md#independent-fields-on-tinyvit)
used two sums of absolute activation codes to admit every tested
projection in one issue per panel. A full adder ties this count.
[Static column packets](research/applications.md#static-column-packets)
also tie it on the entire input box at a cost in routing and decoding.
[The threshold rule](research/results.md#unknown-threshold-radius)
determines when one internal bit suffices, even if the decoder
never sees it. [Shared activations](research/results.md#grouping-return-fields)
can replace a local link with a change of input placement
and a pair of jointly decoded fields.

### When do final codes determine a hardware requirement?

[One complete argument](notes/core/when-final-rounded-codes-force-the-entire-affine-map.pdf)
starts with a clipped residual output. Reachable rounding ties
force affine equality. A spatial projection then limits ordinary
matrix issues. The [paired alternative](research/applications.md#cold-residual-finish)
meets a tighter deadline under explicit port and patch conditions.
[The decision rule](research/program/derivations/spatial-decision.md)
also shows why a sparse edit can fail the test.
[Allowing a code of error](research/results.md#tolerant-filter-rank)
can leave a rank requirement in place even when coefficients may change.
[The access graph](research/results.md#position-dependent-affine-programs)
gives a separate test for position-dependent programs.
[A joint test](research/results.md#width-at-the-clipped-reader)
allows position-dependent approximations across independent blocks.
At one code of slack, equal tap ranks and output ranges can give
opposite decisions about a second return.

### Can a larger convolution window remove a hardware advantage?

[One return per site](research/results.md#one-return-per-position)
has an exact width threshold even when the compiler chooses its
own input transforms. A [64-channel construction](research/applications.md#free-preparation-at-64-channels)
separates the interfaces. The guaranteed margin depends on how
many input regions are independent.
[Steering individual output lanes](research/applications.md#steering-or-splitting)
can replace a second reduction for some filters. A permutation
of filters among readers can remove that option at equal spectra.

[A vector reader](research/results.md#precision-and-routing-at-a-vector-receiver)
can reverse a local precision decision. If part of a cancelling
sum is omitted, refining the rest can increase the worst final error.
[A one-byte comparison](research/applications.md#one-byte-before-a-difference)
identifies when changing weights or moving a sum changes the choice.

[Dependent comparisons](research/results.md#relative-score-precision-at-equal-linear-rank)
can require more bits at the same rank and tolerance.

[Linear readers](research/results.md#packet-width-from-the-joint-range-of-linear-readers)
have a finite width test from their joint range. Even matching
every proper subset of outputs can miss a whole storage unit.

[Adaptive range selection](research/results.md#adaptive-range-selection-for-a-fixed-activation-packet)
retains four-bit labels when a group passes. Its late decision can require
more temporary state than the entire finished packet. A
[late peak](research/results.md#when-a-late-peak-forces-activation-storage)
can force near-raw storage even if only an error bound is specified.
[Two packet designs](research/results.md#trading-scale-bits-for-one-pass-activation-storage)
remove that obstruction. Row supports decide whether splitting the scale
costs extra reduction results. [Joint decoding](research/results.md#joint-returns-for-independently-scaled-matrix-inputs)
can lower this cost but need not remove it. On
[trained RGB weights](research/applications.md#the-independent-rgb-test)
the independent capacity test leaves three returns open. With a
[shared input](research/applications.md#one-stream-for-the-rgb-columns),
three exact sums require at least eight feeds where six sums fit in five.

[Direct bit fields](research/results.md#a-filter-test-for-direct-magnitude-bit-packing)
replace a rank table when the filters forbid two large outputs.

[Independent rows](research/applications.md#when-a-generator-stack-fits)
can make pairing worthwhile. Four-row strips remove that requirement
if boundary units can be shared and the inverse table is elsewhere.

[Haar detail records](research/results.md#minimum-record-widths-for-a-haar-detail-skip)
have an exact local width. Three four-bit fields can fit in eleven
bits with the same decoded labels. A coarse reader changes the bound.

[Choosing a grid before rounding](research/results.md#choosing-a-shared-grid-before-activation-rounding)
costs 27 bits for eight channels on a sign-matrix family. At the same
row limits even variably sized scalar intervals with exact disjoint
sums require more storage.

[Grouped residuals](research/results.md#what-group-statistics-can-recover-after-activation-quantization)
need only one sum per group for optimal worst error if their channel
labels are unavailable. [All six tested projections](research/applications.md#pricing-the-six-qkv-records) exceed the budget for those exact sums.

[Centering before a matrix](research/results.md#the-price-of-rounding-a-centered-activation)
does not force the sum of rounded inputs to vanish. An exact minimax
test shows when sending the sum can replace activation bits and why
the same statistic can fail on a matrix with the same singular values.

[A test on the weights](research/results.md#when-a-mixture-of-output-rows-rules-out-bit-savings)
can rule out unequal precision as a way to save storage while
preserving every row's worst error. The test prices the supported
formats and the channels that must share one setting.
[Six TinyViT projections](research/applications.md#six-trained-projections)
retain the same payload count even where arbitrary intervals save bits.

[What to retain before a choice](research/results.md#when-a-common-reconstruction-costs-an-extra-bit)
can sometimes be decided exactly. If each requested affine row
uses at most one coordinate per independently encoded packet, fixed
scalar intervals suffice. [Overlapping windows](research/applications.md#storage-before-direct-or-transformed-windows)
show how packing two operands together changes that conclusion.

[Shared corrections](research/results.md#the-price-of-repairing-a-shared-error)
link output error to the time a graph choice becomes known.
Even a single correction vector may require retaining every token
when the reader is revealed late. [A TinyViT comparison](research/applications.md#one-correction-across-queries)
shows why a reduction in output error can leave class disagreements unchanged.
[Retiling the dense control](research/applications.md#window-length-and-correction-service)
removes the apparent saving from a three-digit correction.

[On two trained attention blocks](research/applications.md#value-delivery-in-the-final-attention-stage)
the preferred route changes after the output projection. That
worst-case comparison alone did not protect the measured outputs.

[Pointwise layers](research/results.md#joint-support-of-a-matrix-issue)
can even have identical pairwise overlaps on both sides and require
different issue rates. [Retaining 24 inputs](research/applications.md#reusing-one-strip-on-half-the-columns)
closes the gap in a constructed matrix example.
[A source assignment](research/results.md#weight-residency-and-record-lifetime)
then determines whether switching panels requires repeated loads.

[On the trained Swin2SR upsampler](research/applications.md#two-panels-before-pixel-shuffle),
even a free partition serving all readers once needs more
input slots than two ordinary issues provide.
[Pair tests](research/results.md#common-lane-assignments) leave irregular schedules open.

[Two independent returns](research/results.md#spatial-directions-per-issue)
separate matrix issue counts on small patches. Dense windows
can share pixels. A [trained width certificate](research/results.md#dense-filtering-widths)
rules out strictly cheaper ordinary minimal transforms on ten
layers. [A paired schedule](research/applications.md#paired-spatial-service)
meets its modeled interval with independent ports. For complete
4×4 outputs an [ordinary construction](research/results.md#ordinary-dense-blocks)
ties its issue count on eight of ten contracts. [Retiling both engines](research/results.md#staged-line-programs)
gives 26 split issues against at least 30 for an ordinary staged program
on one block. The [cold schedule](research/applications.md#retiled-spatial-service)
fits both stores after bank reuse and needs a wider final sink.
[A final-output test](research/results.md#input-variations-after-fusion) allows
branch cancellation and limits the claim by input routing.
With [the same prepared inputs](research/results.md#equal-activation-panels)
both programs may mix freely across independent blocks. One
ordinary output requires at least 28 issues for one block.
[Binary overflow](research/results.md#wrapped-words-and-final-codes)
preserves this bound for the specified integer graph.
[Pooling slots across channels](research/results.md#shared-port-without-channel-quotas)
requires a separate test of the filter bank. Changing the input
representation remains a separate option.
For isolated tiles [changing the array shape](research/results.md#array-shape-and-input-reuse)
can fail even with a cache. Two independent blocks then match the paired control.

### Can minimum memory and minimum work coexist?

[The exact 15-to-21 step](notes/core/a-memory-step-for-integer-corrections.pdf)
shows how a deadline changes the required record. In the BF16
example with eight shifts and five early products, a four-bit
field is sufficient with 56 correction lanes. With only 48 lanes,
even joint packing at four bits per channel fails. A five-bit
program uses 42 lanes. The result depends on how stored products
can be mixed. It survives independent output scaling for one
dense family but disappears with disjoint weight directions.

### What must survive until the scale is chosen?

[The exact side-memory law](notes/core/the-information-left-after-early-products.pdf)
prices a joint record after part of the matrix computation.
At INT4, retaining zero through four native products changes
the minimum additional states per channel from 29 to 15, 7,
3 and 1. This includes arbitrary linear mixing of output
coordinates under independent weight directions. The products
also occupy space. Check the late work before choosing a code.

### When does knowing the scale earlier matter?

[At a join](notes/core/the-cost-of-a-late-branch-in-a-quantized-projection.pdf)
the late branch supplies values as well as a shared scale.
A common program matches a compiler with advance knowledge for
every early budget under a sharp width condition. Otherwise
the missing information has a price. At 320 input channels,
moving the split from 256 + 64 to 96 + 224 makes one target
cost three early issues instead of one. The code keeps both
predictions and corrections in the original signed digit range.
[Two adjacent registers](notes/core/two-adjacent-reads-for-a-late-quantizer.pdf)
suffice for the optimal total reads with ordered digits, including
nonuniform steps. Their predictions can be wider than one digit.
Only the issued operands and corrections must fit.

### What can a compiler remove?

[Start with the argument and its strongest controls](research/program/derivations/early-matrix-work.md).
The current decision is to keep the early computation method
and withhold a hardware recommendation for this workload.

**Scope.** [The whole projection](notes/core/what-remains-after-all-output-panels.pdf)
can erase a local advantage. Under serialized weight loading
a 32-tick margin on one panel remains 32 ticks over ten panels.
With a short cold window both programs simply preload weights.
[Two weight banks](notes/core/when-double-buffering-eliminates-scale-speculation.pdf) can make ordinary
waiting optimal even for a longer window.

**The execution rule.** [A partial product](notes/core/moving-matrix-issues-before-an-activation-scale.pdf)
can save one issue under every scale when the last input tile
is at most a quarter full and four shifts remain possible.
[A MobileNetV2 check](research/applications.md#mobile-scale)
matches the delayed quantizer through the logits. A fully busy
producer removes the opportunity.
[One active tile](notes/core/when-a-weight-refill-needs-an-address.pdf) gives an exact deadline
test for adding refill destinations or preparing more results
in software.

**Dynamic quantization.** [Split the prediction](notes/core/speculating-on-the-scale-of-a-matrix-input.pdf)
across channels even if one scale will apply to all of them.
For four possible scales and a full row rank projection this can
remove a quarter of the worst-case adaptive terms. The same
speculation changes the side information needed with an early
product. No saving in cycles follows from the rank alone.

**The decision.** [A dependent exchange](notes/core/what-a-second-exchange-saves-at-fixed-output-owners.pdf)
can reduce 64 transfers to at most 34 at fixed input and output
owners on a specified BF16 family. A software schedule is sufficient.
For unrestricted real inputs the proof uses the set of possible
responses to an unknown query. [After a late rounding choice](notes/core/how-many-corrections-must-wait-for-activation-rounding.pdf)
the allowed number of fixed and adaptive corrections determines
which early matrix results can be completed.
[A service check](notes/core/when-a-late-bias-frees-matrix-issue-slots.pdf) shows why the time of the
reply and the vector throughput can change the decision.
[With saturation](notes/core/sharing-a-late-correction-despite-arbitrary-early-guesses.pdf), response classes predict
whether arbitrary early guesses can replace indexed corrections.
If bias changes can be hidden, grouping already matches the schedule.

**The general result.** [A finite set of queries](notes/core/how-many-bits-must-survive-a-graph-cut.pdf)
determines the leading number of bits for each interface in a
stream or tree with no feedback across that interface. All widths
can be attained together for Lipschitz definable outputs. This
prices information at high accuracy, leaving service to check.

**Why it happens.** [Matrix operands](notes/core/directional-communication-for-a-matrix-product.pdf)
and [fused outputs](notes/core/observable-interactions-across-an-accelerator-cut.pdf)
admit communication bounds without a prescribed intermediate format.
[Two reads](notes/core/which-positions-to-aggregate-before-transmission.pdf)
can determine an optimal partition. [Fusion](notes/core/communication-after-a-global-reduction-is-fused.pdf)
can remove the extra price entirely.

**Evidence.** [A trained context](notes/core/placing-a-shared-source-before-spatial-pooling.pdf)
separates two layouts. [The next projection](notes/core/when-the-projection-already-pays-for-the-update.pdf)
absorbs the whole update in a mandatory channel exchange.
These comparisons have different output contracts.

### What must a spatial accelerator retain?

- **Result.** [The tighter endpoint](notes/core/when-both-ends-constrain-spatial-order.pdf)
  limits traffic savings. [Adaptive replay](notes/core/paying-for-adaptive-replays-of-spatial-inputs.pdf)
  can replace auxiliary storage at the same asymptotic transfer count.
- **Reason.** [Unfinished windows](notes/core/memory-across-unfinished-convolution-windows.pdf)
  can force many possible answers. [Matched dense filters](notes/core/two-dense-filters-with-different-memory-requirements.pdf)
  show why the nominal graph alone cannot set the price.
- **Evidence.** A [TAESD prediction](notes/core/the-distance-between-activation-scales.pdf)
  distinguishes two four-bit contracts at 68 KiB. A [replay program](research/applications.md#taesd-residual-output)
  preserves the unsigned contract with 1,418 extra vector visits.
- **Shared input.** [The whole residual block](notes/core/what-an-identity-path-keeps-live.pdf)
  rules out 84 KiB in one pass. A 128 KiB target remains open.
  [One code](notes/core/two-read-widths-for-one-activation.pdf) serves a 41-byte
  operand and a bitwise bypass in 125 bytes per site.
  [After window reuse](notes/core/when-a-narrow-tap-changes-line-service.pdf), both
  grouped codes need 578 local lines per 256 interior sites.

- **Decision.** Check [both neighbors](notes/supporting/two-orders-between-residual-normalizers.pdf)
  and [compiler options](research/program/derivations/producer-order-decision.md)
  before proposing hardware. An interface limit need not survive fusion.

### Related results

[From output accuracy to one schedule](notes/core/from-output-accuracy-to-an-activation-schedule.pdf)
starts with a final numerical requirement and returns a storage
profile and read assignment for an already live source.
The same assignment reaches the minimum at every cut under
the equal-alphabet condition.
[Late address control](notes/core/when-late-address-control-replaces-early-information.pdf)
identifies when a program can reach the same retained size even
if the numerical request arrives after encoding.
[Compiling the record](notes/core/compiling-activation-storage-through-a-late-choice.pdf)
also prices memory during production and the reply link.
[Placement](research/program/derivations/activation-record-placement.md)
shows when equal traffic still requires different ports.

[What survives the final convolution?](notes/core/when-the-last-projection-needs-the-early-channels.pdf)
A trained SDXL suffix can require more information than three
BF16 words per early site. [Replay control](notes/core/how-many-replay-plans-does-a-decoder-need.pdf)
extends the argument to changing visit orders on the specified
operator domain. [Regeneration](notes/core/checkpoint-placement-across-residual-normalizers.pdf)
prices a different option for two residual pairs when their
source is still available. [Early group release](notes/core/how-early-group-release-changes-regeneration.pdf)
bounds the work remaining after partial accumulation and overlap.

[When four bits can include the scales](notes/core/when-four-bits-can-include-the-scales.pdf)
derives a storage limit and two layouts at fixed FP4 values.
The [evidence](research/applications.md#e2m1-storage) uses SANA
activations, separately from the SDXL work bound.
[The same matrix reader](notes/core/when-reuse-substitutes-for-an-activation-codec.pdf) tests both
layouts. Retaining seven lines changes the timing decision.

[Activation precision after weight conversion](research/program/README.md#which-activation-result-must-survive)
links [the numerical interaction](research/results.md#activation-effects-with-quantized-weights)
to a [two-scale integer input](research/results.md#early-activation-conversion)
and bounds [approximate reproduction](research/results.md#distortion-under-limited-early-memory)
under a fixed memory budget.

[From RGB output to a memory decision](notes/core/when-normalization-forces-replay.pdf)
derives a choice between storing a compressed copy and reading
whole input vectors again. The decision changes with the transfer
granule. It uses a constructed decoder on an archived graph.

[One design decision from the graph](notes/core/a-single-test-for-storage-prefetch-and-response-time.pdf)
connects the required numerical distinctions to a deadline. Its test
returns the early transfer, retained bits and late response, or rules
out the interface even with arbitrary coding and interaction.

[What a read port buys](notes/core/which-reads-can-save-a-discarded-matrix-result.pdf) gives an exact
compiler test when each input fills one word. It explains when
adaptive reads cannot beat static scheduling and why the conclusion
changes for narrower inputs.

[Result storage and advance information](notes/core/when-one-result-slot-replaces-advance-information.pdf)
derive when a controller can match an informed schedule. One extra
slot can change whether future input flags are needed at all.

[What graph sharing buys](notes/core/how-a-shared-input-limits-precision-exceptions.pdf) gives a
fixed-weight example where eight separately necessary precautions
cannot all be necessary on the same input. It prices the observation
needed to choose before the dot. Start with the
[decision and its limits](research/program/SYNTHESIS.md#which-costs-can-share-a-budget).
[Testing the trained bank](research/applications.md#trained-filter-control)
eliminates this particular need for adaptation on the selected LTX layer.

[Window-dependent quantization](notes/core/window-dependent-quantization-and-minimal-filtering.pdf) gives the exact
product count for overlapping receivers on a common transform grid.
The [replay](research/applications.md#window-code-check) separates
the arithmetic result from the cost of a narrow matrix port.
[Exact digit counts](notes/core/exact-filtering-at-a-fixed-operand-width.pdf) show why the comparison
with direct filtering can reverse between image and video stencils.
[A bounded return path](notes/core/a-four-destination-inverse-for-volume-filtering.pdf) reduces peak update
demand and gives a full schedule with a buffered spatial control.
[Window labels and accumulator layouts](notes/core/what-a-window-code-must-tell-the-accumulator.pdf)
determine when that service is possible under dynamic quantization.
[A compiler control](notes/core/when-resident-panels-replace-a-return-queue.pdf) gives the least pending
payload under the stated two-panel overwrite rule.

[Five cuts for a local memory interface](notes/core/five-cuts-for-a-local-memory-interface.pdf)
derives all feasible storage splits from a graph schedule. The same
bounds choose one device across independent execution menus.
[Which activation bytes determine capacity?](notes/core/which-activation-bytes-determine-capacity.pdf)
locates the records where a change of encoding affects that choice.
[Early information](notes/core/causal-storage-and-the-price-of-early-information.pdf) prices what the controller
must know before a graph branch.

[Two instants determine storage and copy cost](notes/core/two-instants-determine-storage-and-copy-cost.pdf)
derives a placement algorithm for arbitrary production and final read
orders across a shared event. It also shows when transfers in both
directions are unavoidable.

[Two cuts of an expansion and contraction](notes/core/two-cuts-for-an-expansion-and-contraction.pdf)
connect the graph to a concrete choice among compact records, fixed
placement, local copies and changing the role of empty sectors.

[Which slots must actually change role?](notes/core/which-live-values-force-a-bank-change.pdf)
derives a hardware choice from the identities of surviving values.
Equal pressure at every step can still give different answers.

[Compiling a graph with one global dependency](notes/core/one-global-dependency-and-many-local-graphs.pdf)
connects matrix and vector dependencies, recomputation and the amount
of storage that has to change role. Its worked example varies the
statistic inputs while keeping matrix dimensions fixed.

[How much local memory must change role?](notes/core/how-much-local-memory-must-change-role.pdf)
derives a threshold against the best fixed division of input and sum storage.
The answer changes with the cost of loading weights.
[Arbitrary row order](notes/core/graph-release-and-the-price-of-retention.pdf)
tests whether the conflict survives compiler retiling.
[Overlap](notes/core/bank-choice-with-overlapping-transfers.pdf)
derives a bank budget for avoiding transfer stalls on both sides of a
vector dependency.

The [panel scheduling proof](notes/core/weight-programming-and-accumulator-spills.pdf) gives the minimum
partial-sum traffic at a fixed budget of weight loads. It shows when
the numerical contract changes the cheaper schedule.
The [streaming bound](notes/core/memory-while-opening-shared-projections.pdf)
accounts for keeping inputs until every output can start.
The [joint test](notes/core/choosing-which-operand-to-retain.pdf)
asks which operand to retain across a nonlinear chain.
The [compiler control](notes/supporting/when-staged-reads-match-a-direct-route.pdf)
replaces direct operand reads with bank-aware copies under explicit timing conditions.
[Precision by producer order](notes/core/precision-by-producer-order.pdf)
connects the final error allowance to which group should be emitted last.
The [gate comparison](notes/supporting/when-a-gate-changes-the-precision-choice.pdf)
asks when a runtime choice improves on a static one.

Which hardware capabilities does a family of graphs need? Start with
[family cost](notes/core/price-of-generality.pdf) and [program construction](research/program/derivations/graph-to-precision-design.md).
Then follow [steps 20–33](notes/README.md#core) from coordinated rounding to
the [choice of observations and corrections](notes/core/observations-and-correction-modes.pdf).
The [placement test](notes/core/safe-correction-before-matrix-readers.pdf)
shows why the same correction can be safe before a matrix product and
harmful before a padded convolution. The
[rank and storage test](notes/core/rank-and-row-crossover.pdf) asks how
many directions must survive until a vector operation resolves and
whether the saved bits can pay for them. The
[read-order bound](notes/core/reading-before-release.pdf) derives which
directions can be released and how many matrix rows must stay live.
[Precision and issue order](notes/core/precision-and-issue-order.pdf)
derives a case in which every fixed order needs more memory than a
choice driven by the current activation formats.
The [deadline test](notes/core/deadline-and-precision-order.pdf)
derives the conflict from two outputs sharing one input and shows
how a row-wise schedule can avoid it when the graph changes.
The [collective error test](notes/core/collective-error-and-unread-inputs.pdf)
shows why a conflict can persist when each contribution is below tolerance
and how moving an operation across the interface can resolve it.
The [routing test](notes/core/routing-and-retained-activations.pdf) chooses how much of
a future branch to resolve before transferring activations. Partial
selection can be the only way to meet both deadlines.
The [score test](notes/core/score-observations-and-placement.pdf)
derives which early choices an actual maximum over linear scores permits.
The [finite code bound](notes/core/finite-activation-codes-at-branch-boundaries.pdf)
determines how the final tensor changes the price of omitting a branch bit.
The [shared producer test](notes/core/shared-producer-and-branch-information.pdf)
uses the matrix rows to choose between recovering a sign and approximating
its effect on the output.
The [SANA application check](research/results.md#recomputable-data)
finds an available gate and a different constraint on the service of
spatial boundaries.
The [final-time comparison](notes/core/end-to-end-value-of-early-results.pdf)
determines when earlier data can help after both compilers choose their
best plan and how much an unrealizable graph can inflate the advantage.
The [precision feedback rule](notes/core/feedback-and-activation-precision.pdf)
derives which groups of activations to refine at runtime from the joint
needs of their readers. A short request for extra data can save time.
The [placement bound](notes/core/precision-feedback-under-compiler-placement.pdf)
allows a compiler to move operations and prefetch coded mixtures. It
identifies the transfer windows in which earlier feedback can help.
The [text-conditioning check](research/results.md#shared-conditioning)
shows how a common prompt limits independent refinements across layers.
The remaining choice depends on what it costs to regenerate them.
The [limited reconstruction bound](notes/core/storage-under-limited-reconstruction.pdf)
shows when a short read window requires more stored state than the
source itself. The result depends on overlap between possible matrix
rows and the error allowed after the vector operation.
With [full operand access](notes/core/reconstruction-with-full-operand-access.pdf)
the remaining arithmetic can still force storage. A complete spatial
output and a late choice of one matrix row favor different records.
A [streaming projection](notes/core/shared-preprocessing-and-late-scales.pdf)
turns this choice into an integer design. A late activation scale can
be handled by revisiting weight panels or accumulating a narrow correction.
The comparison proves a storage limit and leaves device timing open.
For [overlapping windows](notes/supporting/spatial-admission-before-scale-selection.pdf),
the same histogram can lead to different storage decisions. The graph
determines which rows each early threshold crossing resolves.
The [serial control](notes/supporting/when-a-second-projection-pays.pdf)
forms the same compact state on one matrix unit. Local accumulation
determines when parallel arithmetic can shorten a finite pass.
In the [two-frame video test](research/applications.md#temporal-projection),
local sums improved modeled completion. The second projection was
unnecessary for the observed scales.

After a break, run `python3 -B research/navigate.py --resume` or use the
[phd-resume skill](.agents/skills/phd-resume/SKILL.md). Both start from
the active question and its latest decision, including the condition for
reopening it.

**When can an accelerator discard part of a tensor and still make a safe,
useful decision later?**

Consider a matrix multiplication in a neural network. An accelerator can
reduce the precision of its input activations to move fewer bytes. Once it
discards the original values, it may lose the information needed to tell
whether the error will matter after a residual addition or normalization.

This research studies which information must survive, how much work it
takes to obtain it, and whether it arrives in time to change an accelerator
decision. The main applications are matrix multiplication and convolution
in compute-intensive networks. At a fixed output tolerance, we ask whether the
change saves cycles, frees memory or reduces energy use.

**[Follow the research argument](research/README.md)** · [Results and assumptions](research/results.md) · [Limits](research/limitations.md) · [Connected experiments](research/applications.md)

## Current findings

[Derive a prediction from the output contract](research/foundations.md#from-an-output-contract-to-a-memory-prediction)
or [choose a memory bound](research/results.md#choosing-a-memory-bound) for a specific schedule.

To [compare hardware for a family of graphs](research/README.md#from-graphs-to-hardware),
separate the costs of one schedule from the resources needed across all
allowed schedules. A [two-resource bound](research/results.md#representative-graphs)
shows when a smaller collection of graphs can certify a design.

**Before using a memory bound**, check the [commitment deadline and wide path](research/results.md#commitment-and-fallback).
An action may be impossible even with the whole observed prefix. A controller
that can decide may still lack the data needed to execute the wide path.

The [evidence audit](research/applications.md#what-the-evidence-can-support)
shows which claims survive fixed controls. In one convolution replay,
a separate serialized input read costs 2,304 model ticks against only
1,176 available before observation.

<details>
<summary>Results by research question</summary>

- **Theory.** The first sixteen [core notes](notes/README.md#core) follow one decision
  through a tensor graph. The order of inputs and the receiving operation
  affect which errors still matter. In a [two-panel construction](research/results.md#optimal-memory),
  learning which output matters only after releasing the input can require
  as many bits as maintaining both decisions separately, up to a constant.
- **What can the next operation expose?** For a [matrix followed by a squared norm](research/results.md#moving-decision-boundaries),
  a past column in the span of the active block can share its counters.
  An orthogonal component needs a separate scalar at the decision precision.
  The same test distinguishes a normalized output compared with a new
  input from two outputs compared with each other.
- **Can the summary be updated?** For a [binary dot product followed by ReLU](research/results.md#monotone-receivers),
  one bit suffices at each cut with full access to the prefix. Updating
  from the previous state alone takes $\log_2 N+O(1)$ bits over $N$ inputs.
  For [one RMSNorm coordinate](research/results.md#normalization-context), learning
  the contribution of the other coordinates early saves at most a constant
  number of bits in the worst case.
- **Which combinations matter?** For [two accumulating rows](research/results.md#decision-directions),
  a threshold on their difference can require one counter. Certifying
  the same answer using independent coordinate intervals can require two.
  A contrast interval recovers the first bound. With [cyclic input groups](research/results.md#cyclic-reductions),
  the number of visits can change the leading cost at fixed input volume.
  For a fixed number of [complete reductions](research/results.md#conditional-order),
  conditional dimensions also give a rule for choosing their order.
  A [shrinking tolerance](research/results.md#resolution-between-visits) can
  erase the growing memory advantage of longer visits.
  For [one residual test after a sum of products](research/results.md#one-residual-test),
  the number of unfinished pairs determines how much extra information
  must survive as the tolerance shrinks.
  A [larger terminal error allowance](research/results.md#parallel-counts)
  can let two independent counts share one full counter.
  For [general quadratic interactions](research/results.md#quadratic-decisions),
  two orders can have the same rank at every cut and different leading
  memory costs. An extra scalar may survive even when no new edge crosses a cut.
- **Which bit helps?** In a [finite four-panel test](research/applications.md#panel-hints),
  the best early hint changes when LayerNorm removes the common part
  of two channels. The same matrix feeds both comparisons.
- **Who computes the hint?** A common shift removed by normalization
  can still [select the branch](research/results.md#activation-dependent-routing)
  on a tie. What must be remembered depends on how far the branches can
  diverge after selection and on whether the comparison is already available.
- **Which output is required?** With [asymmetric branch updates](research/results.md#directed-margins),
  a joint summary can certify a threshold decision using less memory than
  separate summaries. Requiring the actual branch index removes this saving
  in the two-branch family. For several branches, [pairwise agreement](research/results.md#joint-compatibility)
  can hide a conflict that prevents sharing a counter across the group.
- **Application.** The [three accelerator comparisons](code/README.md)
  separate the value of a better decision, the cost of keeping data alive
  and the effect of a different layout. On the same ConvNeXt inputs, even
  perfect knowledge saves no modeled ticks at one issue rate and many at another.
  The tested low-cost observation missed the useful cases.
- **From a graph to a buffer.** In a [streamed convolution](research/applications.md#in-place-inverse),
  matrix issue order leaves time for a vector consumer to finish before
  reuse. The predicted reservation drops from 36 to 28 KiB for eight
  tiles if both stages can access the same slots on schedule.
- **Open question.** Can a controller obtain enough information during the
  existing input pass to beat the best eligible fixed mode and software
  control after paying for observation, storage and fallback? The timing
  comparisons so far use models. A device-level speedup remains unproven.

</details>

## Where to look

| Question | Start here |
|---|---|
| How does the argument fit together? | [Core reading order](notes/README.md#core) |
| What changes if an assumption fails? | [Supporting derivations](notes/supporting/README.md) |
| Is there a counterexample or a specialized case? | [Reference catalogue](notes/others/README.md) |
| Which measurements or models support an application? | [Experiments and their limits](code/README.md) |
| What does earlier work establish? | [Foundations and topic reviews](literature/README.md) · [Paper index](literature/README.md#paper-index) |
| Where is the analysis of numerical error in simulation? | [Matrix multiplication manuscript](publications/gemm-simulator-accuracy/README.md) · [All publications](publications/README.md) |

[How to add or revise a result](CONTRIBUTING.md) · [Find notes by experiment](research/evidence.md)

## Reproducing a repository snapshot

The submodule at `code/tensor-inference-experiments` records one revision of
[Inference Tensor Graph Experiments](https://github.com/Vokerlee/inference-tensor-graph-experiments).
For a particular result, follow the versioned report
linked from the note or [comparison](code/README.md).

Clone the repository with its submodules:

```sh
git clone --recurse-submodules https://github.com/Vokerlee/edge-ai-inference-codesign-phd.git
```

For an existing checkout, or after checking out a historical revision:

```sh
git submodule update --init --recursive
```

## License

Unless otherwise noted, original written content and figures in this repository
are licensed under the [Creative Commons Attribution 4.0 International license
(CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE)
for the full license text.

Third-party materials retain their own licenses and are excluded from this grant.
