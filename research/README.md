# What must survive until a decision?

[Dissertation map](program/README.md) · [Findings and limits](program/SYNTHESIS.md)

[How to maintain this map](../CONTRIBUTING.md)

Start with a change that could reverse a hardware decision.
A [decoder example](applications.md#a-narrow-matrix-path-with-column-corrections) separates the value of future information from the value of a larger queue. [One write](applications.md#one-final-write-for-the-decoder) and a [local counter](applications.md#a-local-counter-instead-of-a-feedback-wire) can suffice. [Neighbor views](applications.md#which-neighboring-sites-can-replace-controller-memory) can change the required queue.
[Groups](applications.md#independent-issue-in-two-decoders) lose where [pooling](applications.md#when-a-pooled-array-can-replace-corrections) can win with [five groups per lane](applications.md#five-resident-groups-per-lane) even with [equal skips](applications.md#equal-zero-skips-on-two-decoders).

- **Arithmetic.** Compare [retiling](results.md#a-linear-penalty-for-local-convolution-fields),
  [trained shifts](applications.md#a-single-shift-for-trained-winograd-returns),
  [the write path](results.md#a-cold-service-bound-for-a-shifted-column),
  [the partial inverse](applications.md#two-registers-before-a-spatial-return)
  and [the narrower replay](applications.md#one-return-word-per-column).
  Check [traffic](applications.md#one-idle-panel-without-an-extra-register), [access](applications.md#one-fewer-word-without-a-wider-update) and [banking](applications.md#trading-private-accesses-for-result-traffic).
- **Storage.** Check [shared data](applications.md#when-shared-data-remove-or-require-memory), [replay](applications.md#which-activation-packet-to-reread), [carry](applications.md#when-two-carry-values-need-three-states), [ownership](applications.md#who-owns-the-high-activation-plane),
  [timing](applications.md#moving-one-bit-to-the-first-visit), [use](applications.md#one-early-flag-can-replace-a-refinement-store), [codes](applications.md#using-a-quantizer-guarantee-for-early-control), [release](applications.md#a-bit-saved-by-delaying-a-column), [transforms](applications.md#a-transform-can-save-reads-without-improving-fidelity),
  [simpler codes](applications.md#why-an-optimal-pair-layout-need-not-justify-a-pair-unit)
  and [a whole-packet bound](applications.md#one-fewer-packet-before-a-late-mask).
- **Delivery.** Compare [correction](applications.md#pricing-a-vector-correction-at-the-join), [mean and worst service](applications.md#a-deadline-advantage-can-be-small-on-average),
  [port reuse](applications.md#a-shared-port-changes-from-activations-to-weights),
  [observed scores](applications.md#value-words-after-routing),
  [early control](applications.md#a-two-bit-return-before-the-last-eight-packets),
  [windows](applications.md#one-choice-per-window) and
  [bit planes](applications.md#sixty-one-bits-before-a-matrix-product).
- **Final output.** A tighter local bound can lose on [recurrent stereo](applications.md#recurrent-stereo-at-a-fixed-update-bound).

[Column labels](results.md#column-multiplicities-and-one-pass-activation-quantization)
can separate two [equal-rank layers](applications.md#one-byte-before-four-bit-quantization).
[Ten trained banks](applications.md#a-late-activation-peak-at-a-trained-convolution-byte)
also exclude an input byte under a late peak.
[Early messages](results.md#how-much-of-an-activation-scale-must-arrive-early)
trade retained bits for information at a specific graph cut.
[Overlapping requests](results.md#how-storage-pooling-changes-the-placement-of-matrix-work) give a joint placement rule.
[Selective reads](results.md#storage-and-selective-reads-of-a-shared-activation) help [decoder lines](applications.md#u4-scales-on-shared-decoder-lines). [Alignment](results.md#the-reach-of-a-shared-activation-scale) prices shared scales. [Column balance](results.md#activation-replay-and-matrix-discrepancy) prices [replay interfaces](results.md#zero-preserving-replay-at-a-matrix-input).
[The graph can compute the threshold](results.md#the-storage-cost-of-a-centre-computed-by-the-graph)
that determines [one-pass storage](applications.md#the-price-of-replacing-a-square-root).
[Projection size](applications.md#one-scalar-or-a-broad-normalized-projection)
and [the output threshold](applications.md#one-output-bit-at-two-thresholds)
can preserve or mask the cost. [A margin](applications.md#when-a-gate-allows-a-decision-margin)
permits online compression. [A replay budget](results.md#how-partial-replay-replaces-state-at-a-normalized-gate)
can exchange exact state for [packed traffic](applications.md#one-contrast-bit-per-plane).
[One output after rectification](results.md#when-a-sum-of-rectifiers-requires-every-matrix-response)
can require [every early code](applications.md#encoding-before-or-after-the-return-store).
[A fixed projection](results.md#which-matrix-panels-can-be-compressed-before-a-rectified-sum)
changes which [collisions](applications.md#a-single-bias-changes-a-paired-port-budget) are safe.
[Bit packing](results.md#when-bit-packing-removes-a-matrix-port-advantage) can still tie the best pair code.

[Two inward reductions](applications.md#two-inward-reductions-on-one-return-port)
support two readers on one path. For a residual, [activation error](results.md#when-accuracy-forces-a-loss-of-window-reuse)
can force [distinct logical uses](results.md#how-local-quantization-changes-spatial-reuse)
of one source. [Final rounding](results.md#identifying-overlapping-patches-through-final-residual-codes)
can preserve that requirement. [One raster](applications.md#one-raster-through-the-last-scale)
shows how to supply it. [Arbitrary output tests](results.md#the-cost-of-reconstructing-only-part-of-a-spatial-response)
price exchanges with free inputs. The [exact load interval](results.md#the-exact-exchange-budget-at-minimum-matrix-work)
requires a separate [operand test](results.md#a-byte-limit-on-arithmetic-minima-across-batched-strips),
including [nonminimal programs](results.md#extra-products-under-bounded-matrix-operands).
[Equal ranks](results.md#when-a-channel-mask-costs-one-matrix-issue) can hide different issue counts.
[The strip decision](program/derivations/mixing-strip-requests.md)
shows when a fixed local program needs a connection, how
[scale dispatch](results.md#how-scale-tags-can-replace-activation-access) can help and
[when a looser error budget removes it](applications.md#trading-activation-error-for-access-to-a-second-window).
Start with [the exact local cost](results.md#the-exact-cost-of-a-local-convolution-strip),
[the threshold proof](results.md#when-activation-accuracy-forces-a-connection-before-multiplication),
[trained banks](applications.md#specializing-the-program-to-trained-weights)
or [the complete path](applications.md#dynamic-scales-on-a-dense-conditioned-image).
[Weight delivery](applications.md#supplying-weights-on-raw-reuse-ticks)
addresses the stronger control.
[Shared sources](results.md#shared-activations-and-the-links-needed-for-paired-projections)
and [filter codes](results.md#when-a-finite-filter-panel-forces-the-operand-code)
determine when [a common sum](results.md#when-one-accumulator-beats-every-disjoint-pairing)
needs [wider lanes](results.md#the-activation-width-needed-to-benefit-from-shared-returns).
[Regrouping](results.md#when-a-whole-layer-beats-the-projection-grid) can
remove this need on [three branches](applications.md#finite-map-controls-for-a-shared-dilation-filter).
[Transfer prices](results.md#pricing-recomputation-and-live-returns-in-a-shared-convolution)
can still favor recomputing a shared product.

[Tiling](results.md#the-exact-tiling-cost-of-two-changing-activation-scales)
prices a change of activation scale when the receiver adds partial vectors.
[Four groups](applications.md#four-moving-groups-in-a-value-projection)
separate execution of given codes from final logit error.
[Selective coarsening](results.md#the-price-of-relaxing-a-tiled-projection)
connects the weight reference, the reader and chunk capacity.
[Accumulator state](results.md#a-scale-change-inside-an-integer-accumulator)
prices a change within a chunk. [Two spatial results](applications.md#one-matrix-boundary-for-two-readers)
require more internal information at the same return width.
[Segment capacity](results.md#when-recoding-cannot-replace-the-last-bit)
sets a limit on replacing retained bits by arithmetic. [A family of masks](results.md#how-many-weight-configurations-serve-changing-activation-groups)
sets the number of alternative coefficient matrices. [Visit bounds](results.md#from-scale-configurations-to-panel-visits)
price the storage needed to reuse them. [Output tiles](applications.md#four-output-tiles-with-independent-visit-orders)
show why a shared input program matters.
[Stationary weights](results.md#stationary-matrix-weights-under-live-activation-scales)
turn compatibility across inputs into a rank and cycle test. The
[vector alternative](applications.md#one-signed-addition-per-shared-coordinate)
identifies when a second source per lane replaces output slots.
[Decoder support](results.md#the-price-of-mixing-stationary-matrix-results)
prices the connections that a rank test leaves free.

[Precision and delivery](results.md#precision-and-routing-at-a-vector-receiver)
are linked by the downstream operation. In a
[one-byte comparison](applications.md#one-byte-before-a-difference)
an extra bit can raise the error of a fixed partial computation.

[Relative scores](results.md#relative-score-precision-at-equal-linear-rank)
separate source dimension from the cost of redundant requests.

[The joint range](results.md#packet-width-from-the-joint-range-of-linear-readers)
can certify a minimum against arbitrary decoders. This extends
the three-detail example to independent linear rows.

[Adaptive range](results.md#adaptive-range-selection-for-a-fixed-activation-packet)
links packing, worst absolute error and the delay before commitment.
[Peak timing](results.md#when-a-late-peak-forces-activation-storage)
can impose that delay across all encoders for a fixed family of decoders.
[Changing the packet](results.md#trading-scale-bits-for-one-pass-activation-storage)
trades producer storage against the number of row results.
[Shared returns](results.md#joint-returns-for-independently-scaled-matrix-inputs)
require a bound on all matrix answers together. A [trained comparison](applications.md#the-independent-rgb-test)
finds enough modular witnesses but an inconclusive count.
[Broadcast](results.md#the-number-of-answers-on-a-broadcast-matrix-port)
changes the feasible joint range without changing the trained example.

[Filter test](results.md#a-filter-test-for-direct-magnitude-bit-packing).
The missing magnitude bits can be recovered by decoding positions.

[From labels to rows](results.md#when-local-pairs-attain-the-aligned-storage-minimum).
A two-rank code reaches the whole-row storage lower bound on
the largest internal WaveDiff grid.

[The three detail bands](results.md#minimum-record-widths-for-a-haar-detail-skip)
share one input. Their joint range and the downstream filters
give matching upper and lower bounds on the retained field.

[One decision for eight channels](results.md#choosing-a-shared-grid-before-activation-rounding)
limits the total absolute error. Its benefit depends on the weight
magnitudes seen together by every reader.

[Residual summaries](results.md#what-group-statistics-can-recover-after-activation-quantization)
lose channel identity. Column distances bound the number of channels that must remain distinct. [Six projections](applications.md#pricing-the-six-qkv-records) require more side bits than the shorter prefixes save.

[A vector operation before the matrix](results.md#the-price-of-rounding-a-centered-activation)
changes the feasible errors. [Two matched matrices](applications.md#one-sum-before-the-matrix)
distinguish the effect of knowing one rounded sum.

[A row mixture](results.md#when-a-mixture-of-output-rows-rules-out-bit-savings)
can exclude savings relative to a uniform quantizer. [Matched row
histograms](applications.md#choosing-precision-before-profiling) can still
give different bit budgets. [Six trained projections](applications.md#six-trained-projections)
exclude a full payload reduction even where the bit count improves.

[Independent packet coding](results.md#when-a-common-reconstruction-costs-an-extra-bit)
links required storage to the incidence of future affine rows.
[Direct and transformed windows](applications.md#storage-before-direct-or-transformed-windows)
separate a common input from a decoder that answers the requested operation.

[The correction price](results.md#the-price-of-repairing-a-shared-error)
distinguishes how much error can be removed from how much information
must be retained. [An attention construction](applications.md#one-correction-across-queries)
moves the exact product after token aggregation. In two trained blocks
it reduces output error more than centering the activations first.
[Combining orientations](results.md#the-matrix-cost-of-a-late-attention-correction)
reduces writes at full lane use. [The window threshold](applications.md#window-length-and-correction-service)
also depends on how the dense control is tiled.

[Independent attention mixtures](results.md#value-delivery-through-attention)
give an exact comparison on a larger domain. [Two TinyViT blocks](applications.md#value-delivery-in-the-final-attention-stage)
show why local value error and the actual reader can disagree.

[Joint support](results.md#joint-support-of-a-matrix-issue)
determines when one activation vector serves all lanes of a
pointwise projection. [Two matched masks](applications.md#reusing-one-strip-on-half-the-columns)
lead to different hardware decisions despite identical pairwise overlaps.
[Weight residence](results.md#weight-residency-and-record-lifetime)
links the lifetime of those inputs to the number of panel loads.

[One activation, several projections](results.md#one-layout-for-several-projections)
links a late numerical decision to the common bank placement.
[The design comparison](applications.md#choosing-a-return-for-several-projections)
prices reordering, a range indicator and return wiring.
[On TinyViT](applications.md#independent-fields-on-tinyvit)
a [threshold compiled from weights](results.md#one-pass-activation-threshold)
preserves every observed quantized result with separate fields.
[Joint fields](applications.md#static-column-packets) remove the
need for this test at the same issue count.

[A complete residual comparison](applications.md#cold-residual-finish)
links final codes, matrix issues, skip lifetime and a cold deadline.
[The proof](results.md#when-final-codes-identify-a-row) gives
a test for other masks and the limits of transfer.
[Mask isolation](results.md#mask-isolation) rules out this argument
for coarse sparse blocks. On complete 4×4 outputs an
[ordinary program](results.md#ordinary-dense-blocks) reaches the same
32 issues on eight of the ten archived integer contracts.
A [mixed transform](results.md#staged-line-programs) cuts the split
count to 26 on those ranges. The strict comparison requires a
staged competitor and depends on overlap.
[Bank reuse and a wider sink](applications.md#retiled-spatial-service)
preserve a small cold margin in the model.
[Input variations](results.md#input-variations-after-fusion) give an
alternative lower bound without requiring exact intermediate results.
[Matching the activation panel](results.md#equal-activation-panels)
isolates the effect of sending both products to a common destination.
[Wrapped sums](results.md#wrapped-words-and-final-codes) connect
the last rounding operation to the number of usable return bits.
[One common input port](results.md#shared-port-without-channel-quotas)
can still separate the designs without equal channel quotas.
[An exact width test](results.md#one-return-per-position) removes
the prescribed input transforms at one issue per position.
[Changing the width](applications.md#free-preparation-at-64-channels)
can separate two destinations even on a connected image.
[Independent output routes](results.md#independent-column-routes)
remove the common direction requirement. [Matched filters](applications.md#steering-or-splitting)
then need different amounts of shared activation data.
[Filter factors](results.md#filter-incidence-at-saturation)
exclude all complete two-issue partitions on a
[trained subpixel convolution](applications.md#two-panels-before-pixel-shuffle).
[Pair compatibility](results.md#common-lane-assignments) can miss the cost of serving all lanes together.
[Receiver alignment](results.md#tolerant-filter-rank) can decide
which spatial directions survive a final tolerance even when
the spectra of the individual channels agree. A [forest of input sites](results.md#position-dependent-affine-programs)
also handles position-dependent affine rows on a suitable input domain.
[The clipped reader](results.md#width-at-the-clipped-reader)
can still exclude a change of spatial basis across a whole batch.
[A matched control](applications.md#one-code-two-width-decisions)
admits a cheaper replacement at the same tolerance.
[Reshaping the array](results.md#array-shape-and-input-reuse)
is a separate choice. Input delivery can limit every fixed rectangle.
For two blocks the [arrival of the comparison score](results.md#exchange-before-a-quantized-return)
can change the minimum local exchange at fixed port width.
[An interval of late thresholds](results.md#unknown-threshold-radius)
gives an exact test and a shared decoder.
[Input placement](results.md#grouping-return-fields) can
reduce the number of fields that must be decoded together.

[Rounding before normalization](results.md#when-rounded-attention-must-keep-the-entire-value-prefix)
can require the whole shared value prefix after score fusion,
even when the consumer has three output levels.
[Moving values to the consumer](results.md#when-one-possible-maximum-step-changes-a-packet)
instead puts a price on the maximum still unknown at the matrix port.
[Receiver replay](applications.md#choosing-the-normalization-target)
preserves the bound but reopens the numerical choice.
[Relative mass limits](results.md#scale-labels-for-normalized-mixtures)
turn local rounding into a global scale design.
[Integer row limits](results.md#normalized-products-with-bounded-integer-rows)
price the operand and the accumulator separately.
[A shared value sum](results.md#one-more-observation-of-the-value-matrix)
beats the best uniform error of an arbitrarily decoded single return.
[Finite checks](applications.md#shared-value-sum-and-signed-partials)
preserve the bound and reject a fixed narrow substitution.
[Late group sums](results.md#late-sums-and-exact-accumulator-width)
can permit exact recovery despite wrapped partials.
[Winograd](results.md#binary-returns-for-an-integer-winograd-inverse)
uses a joint carry record to preserve the direct integer result.
[Five trained layers](applications.md#binary-returns-on-trained-spatial-filters)
expose both the benefit and the operand limit.
[Spatial directions](results.md#spatial-directions-per-issue) separate
issue counts on independent tiles even with joint encoding.
[Early division](applications.md#paired-spatial-service) removes the state
on those five layers and prices the complete integer schedule.
[Dense reblocking](applications.md#dense-reblocking) fails the byte
rank test even with transform selection from trained weights.

[Matrix return count](results.md#matrix-returns-under-row-releases)
has a sharp value under arbitrary row releases. The same
geometry can favor one sum or require two to meet a deadline.
A full batch also forces activation headroom and live storage.
[An entire denoiser matrix graph](applications.md#grouped-rows-in-a-latent-denoiser)
limits the payoff even where a projection benefits.

[A sharp memory step](results.md#when-four-bits-cannot-meet-the-lane-budget)
links remaining information to correction lanes. The minimum
alphabet for one budget can be impossible at the other.
[The finite program](applications.md#bf16-memory-step) checks both directions.
[Physical packing](results.md#when-side-data-fit-the-result-allocation)
can absorb the increase while weight access stays limiting.

[A repeated deadline](results.md#period-and-deadline-at-a-join)
can justify early work even when it cannot increase throughput.
Two logical register reads can fit one physical access.

[Video filtering](results.md#when-earlier-frames-cannot-buy-earlier-products)
can prohibit early work even with known scales. A frame in the
cache does not imply a product can be moved at minimum work.
[Padded matrix issues](results.md#when-padded-issues-reverse-the-product-decision)
reverse this decision in two precise ranges.

[At a join](results.md#the-price-of-a-late-branch) a branch
can delay both a scale and a matrix operand. Price them separately
to decide whether learning the scale earlier could help.

[All output panels](results.md#one-window-for-all-output-panels)
share the early window. [Double buffering](results.md#when-ordinary-overlap-is-optimal)
can eliminate the margin. [Through the classifier](results.md#a-cold-path-through-the-classifier)
the two barrier deficits bound even a perfect early program.

[Where a weight load may start](results.md#choosing-a-refill-destination)
determines how many early predictions need to coexist. A fixed
address can suffice if time and pending storage are both available.

[Instruction budgets](results.md#one-early-issue-for-four-scales)
give a sharp width threshold and a choice between common-case
and worst-case predictions. [MobileNetV2](applications.md#mobile-scale)
checks the arithmetic and a control with no free issue slots.

[Shared scale decisions](results.md#one-projection-two-resource-prices)
link retained responses and matrix repair directly. The most
efficient prediction for repairs can make extra metadata necessary.

[Required bits](results.md#simultaneous-interface-widths)
follow from the dimension of all future responses for a class
of real tensor graphs. Pricing a finite activation alphabet or
a deadline requires a different step.

[Delayed rounding](results.md#fixed-and-adaptive-corrections)
gives an exact capability curve for joint quantization and matrix
execution. [Two projections](applications.md#service-through-the-second-projection)
show when ordinary bias support suffices and saturation invalidates it.
[Response classes](results.md#how-many-packets-can-share-a-correction)
then bound an entire class of reordering and prediction strategies.

[Exchange order](results.md#the-price-of-sending-before-pairing)
changes the price with both owners fixed. [Final interactions](results.md#final-interactions)
bound arbitrary messages. [Joint synthesis](results.md#choosing-positions-jointly)
and [fusion](results.md#only-the-fused-answers) select what can be omitted.
An [observed layout effect](applications.md#shared-source-context) disappears
at [another output](applications.md#context-expansion).

[Directional communication](results.md#directional-product)
allows arbitrary interaction with the owner of the other operand.
It needs no prescribed internal matrix format.

[Shared residual input](results.md#identity-path-storage) distinguishes
the branch that preserves a value from the branch that forces a delay.
[Two read widths](results.md#two-read-widths) gives an exact code.
[Read count](applications.md#reversible-taps) determines which width to use.

[Adaptive source replay](results.md#adaptive-spatial-replay) and
auxiliary transfers obey the same combined growth law under
the stated packet and first-visit constraints.

[An independent decoder](applications.md#taesd-residual-output)
tests the receiver through a skip and ReLU. [Scale spacing](results.md#distance-between-scales)
gives a further deduction at unchanged arithmetic.

[Equal nominal graphs](results.md#two-dense-filters) can require different
buffers. A second reader of the rounding residue changes the decision.

[Both orders](results.md#two-ordered-interfaces) jointly set the rate of
auxiliary transfers for mandatory packets. A fused summary can
remove the delivery obligation.

[Neighboring reductions](results.md#neighboring-reductions)
change which software schedule is cheaper even when the arithmetic
within each comparison is fixed.

[Source order](results.md#source-order-and-auxiliary-traffic)
links a numerical requirement to a range of selectable rows.
[Graph feasibility](program/derivations/producer-order-decision.md)
sets the remaining test before a hardware proposal.

[Unfinished windows](results.md#unfinished-windows) use the
future values of a local operator to force a scale and expose a
difference in the rounded output. [Replay](applications.md#window-replay)
changes the feasible program.

[A schedule from the receiver](results.md#one-schedule-for-every-storage-cut)
derives the extra storage needed when another branch keeps the source.
[Late control](results.md#when-an-address-can-replace-advance-information)
tests whether the request can arrive after the write.
[One compiled program](results.md#storage-and-traffic-in-one-program)
fits the writer and prices the replies to the consumer.

[Which addresses must remain selectable?](results.md#replay-control)
relates the [trained projection](results.md#trained-terminal-contrast)
to replay. A tighter prediction requires a common request.
[Regeneration](results.md#regeneration-across-residual-blocks)
prices a compiler reopening a shorter description.
[Early group release](results.md#early-group-release) shows
what can survive a change of schedule.
[Scale storage](results.md#scale-storage-and-access) prices
the width and access pattern of an alternative representation.
[Feeding the matrix unit](results.md#reuse-and-the-projection-deadline)
shows why saved bytes need not advance the last issue.
[Weight and activation precision](results.md#activation-effects-with-quantized-weights)
can interact even at fixed activation widths. The
[scale decision](results.md#scale-choice-across-a-stream-boundary)
links the comparison objective to early storage.
[An early conversion](results.md#early-activation-conversion) changes
the map to fit a smaller boundary record.
[Approximate responses](results.md#distortion-under-limited-early-memory)
bound the cost of imitating a delayed conversion.

[Start at the final tensor](results.md#whole-vector-replay) to see how
normalization can force retention even after an arbitrary early
calculation. [The certificate](applications.md#late-group-certificate)
separates the topology, numerical witness and memory layout.

[Start with the hardware decision](results.md#five-cuts-for-a-local-memory-interface)
when positions, lifetimes and service windows are known. Compare
only schedules that satisfy the same numerical contract.

[Two instants](results.md#two-instants-and-both-copy-directions)
give an assignment and a lower bound for one shared dependency,
including traces with overlapping groups of resident weights.

[A second weight context](applications.md#resident-return) can
reverse the design decision by changing the schedule itself.

[Expansion and contraction](results.md#two-cuts-of-an-expansion)
give the complete chain from a global dependency to a compiler
construction and a conditional memory design.

[Persistent values](results.md#permanent-slots-and-live-copies)
determine whether the same physical slot can stay dedicated. This
changes the price of flexibility even when every peak is unchanged.

[The finite projection](applications.md#finite-projection) tests
whether a peak actually requires flexible banks. An ordinary placement
can tie the best service if the producer and vector path support it.

[Start with the compiler](results.md#one-global-dependency) for a
repeated local DAG with one shared event. It derives when a matrix
operation can move, when it must run twice and when a narrower
input changes the required bank roles.

[Transfer overlap](results.md#overlap-and-bank-choice) turns an input
and sum tradeoff into intervals of bank assignments that can hide traffic.
The worked example charges staging and the change of role.

[Graph release](results.md#graph-release) distinguishes a mandatory
wait for a vector result from a wait created by one compiler order.

[Changing the role of memory](results.md#switchable-storage) compares a
family of switchable interfaces with all fixed splits. It prices both
displaced sums and repeated reads of a displaced input.

The [matrix panel bound](results.md#matrix-panel-traffic) connects arithmetic
order to the traffic needed to keep intermediate results local.
The [shared input bound](results.md#opening-shared-projections) then asks
which memory is needed while the producer is still issuing inputs.
The [joint result](results.md#operand-residency) gives a design rule
for a nonlinear stage between two matrix products.
Check the [copy schedule](results.md#staged-operands) before adding a bypass.
[Precision by producer order](results.md#precision-by-producer-order)
links the receiving operation to the placement, format and timing of a record.
The [gate comparison](results.md#gate-dependent-choice) separates a
robust guarantee from error after the actual rounded operation.

The [family design question](program/derivations/price-of-generality.md)
links the information required by later readers to choices about which
hardware capabilities to retain together. The
[matched affine control](program/derivations/affine-baseline-equivalence.md)
shows why reproducing a numerical representation leaves the architectural
choice open.

The [design argument](program/derivations/graph-to-precision-design.md)
connects [joint decisions](results.md#restoring-precision) to the
[state needed for a shared write](results.md#state-for-shared-reductions).
A [gated product](results.md#precision-before-a-gate) can require additional
information even at a fixed output tolerance. Before collecting it, test
[what the downstream operation can correct](results.md#observations-and-corrections).
A [rule for unseen inputs](results.md#placing-a-correction) then determines
when a shared correction works before all readers and when to move it
to a particular branch. The [correction budget](results.md#correction-budget)
tests whether the error directions fit before the gain is known.
[Read order and live state](results.md#reading-before-release) derive
the cost of learning a gain from the same stream that feeds a product.
[Precision and issue order](results.md#precision-and-issue-order) show
when the activation format must also influence which gate arrives first.
[One output deadline](results.md#one-output-deadline) derives the
conflict from the two branches and gives a counterexample at the same shapes.
[Collective error](results.md#collective-error) extends the test to
small contributions and a consumer that can accept intermediate sums.
The [routing decision](results.md#routing-and-retention) then asks
how much selection work can precede a transfer when both share a deadline.
The [score test](results.md#score-observations) prices what a maximum
can actually reveal in that window.
[Finite activation codes](results.md#finite-activation-codes) ask
whether that information is needed after the remaining vector operations.
Equal per-channel bounds can hide different joint transfer costs.
The [shared producer](results.md#shared-matrix-producer) determines
which alternatives can occur with the same visible activations. It
also gives a direct approximation to the signed term.
The [SANA check](results.md#recomputable-data) excludes that signal
at a gated residual and distinguishes the need to retain data from the
cost of recomputing it.
The [final-time test](results.md#final-completion) asks whether any
continuation can exploit earlier data after both schedules are optimized.
It also bounds the error from admitting impossible continuations.
For a single graph [runtime precision feedback](results.md#precision-feedback)
can reduce service when different inputs require different refinements.
The union across simultaneous readers determines the demand on each input.
[Compiler placement](results.md#feedback-and-prefetch) can change where
that demand becomes visible. Bounds from the physical inputs still apply
if all paths to the final output are counted.
In [text-conditioned generation](results.md#shared-conditioning)
one prompt feeds many projections. Count the joint possibilities at
the source before treating layers as independent.
A [short recovery window](results.md#limited-reconstruction) can still
force expansion. The required storage depends on which outputs remain
possible and how the final operation separates them.
With [all operands resident](results.md#arithmetic-recovery), a joint
input footprint determines the residual product count for a variable
filter. A late choice of one row can instead favor mixed partial sums.
For a [late scale](results.md#late-activation-scale), the kind of
information stored determines whether the weights must be read twice.
[Spatial admission](results.md#spatial-admission) shows how the window
dependencies and known weights determine the live storage comparison.
[Projection service](results.md#projection-service) separates that
storage decision from the need for concurrent arithmetic.
The [temporal test](applications.md#temporal-projection) preserves the
integer output while distinguishing the two hardware decisions.

An accelerator receives an activation, uses it in a matrix product and
releases its storage. A later residual addition can cancel a discrepancy.
A normalization can change which part of that discrepancy matters. Could a
summary made before release tell us whether the cheaper execution is safe?

[Find notes by experiment](evidence.md) · [Foundations](foundations.md) · [Results](results.md) · [Limits](limitations.md) · [Applications](applications.md)

## From graphs to hardware

**Which capabilities can a device give up and still run every graph in a
workload family?** Fix output quality, deadlines and inputs before comparing
designs. For local image and video generation, a convolution-heavy decoder
and a graph with long residual paths can impose different constraints.

| Step | What passes to the next step | What could invalidate the inference |
|---|---|---|
| 1. Identify the downstream operation | [Distinctions the receiver needs](foundations.md#common-futures) constrain acceptable errors and retained information. | A different normalization or a second reader changes the test. |
| 2. Compare implementations | [Precision and fallback](results.md#commitment-and-fallback), [im2col and Winograd](../notes/supporting/winograd-im2col-hardware-comparison.pdf) give alternative ways to implement an operation. | A cheap choice may need information that arrives after issue. |
| 3. Price a schedule | [Reader lifetimes](results.md#last-read) and [mandatory transfers](applications.md#a-quantitative-rejection-test) constrain a particular implementation. | Reordering or recomputing can remove a specific overlap. |
| 4. Derive a graph requirement | At fixed capacity take the least cost over **all** eligible plans. | An unexamined legal plan can defeat a claimed lower bound. |
| 5. Derive a device requirement | For separately compiled graphs take the largest of those minima. [Representative graphs](results.md#representative-graphs) can preserve this requirement. | A common policy chosen before the graph is known can cost more. |

**Open problem.** Which structural dependencies force a resource cost
under every admissible transformation? A prediction derived from such a
dependency needs a held-out test. A counterexample at step 3 sends the
analysis back to step 2. A new accuracy requirement sends it back to step 1.

## Information needed for a decision

[Start with the argument](foundations.md#from-an-output-contract-to-a-memory-prediction) if the output contract is new.
[Check the experimental claims](applications.md#what-the-evidence-can-support) against the strongest available controls.
[Choose a memory bound](results.md#choosing-a-memory-bound) by input order,
available continuations and whether the tolerance decreases with length.

```mermaid
flowchart TD
    G["What future decisions can separate two histories?"] --> O["What can be observed before release?"]
    G --> R["Which input differences can reach the output?"]
    R --> P["Which groups have already arrived?"]
    R --> T["What can a later hint or residual expose?"]
    P --> M["Which summaries support every update?"]
    T --> M
    O --> C["Check output quality, lifetime, capacity and time"]
    M --> C
```

The proof paths below give conditions for each step. A memory bound
alone cannot establish a timing gain.

| If you want to understand… | Follow this path |
|---|---|
| Why equal low-bit codes can lead to different decisions | [Common futures](foundations.md#common-futures) → [lost distinctions](limitations.md) → [overlapping convolution windows](applications.md#convolution) |
| Why a one-bit answer may be expensive | [Observation work](results.md#observation) → [early eligibility](applications.md#matrix-decisions) |
| Why the same matrix product can need different storage | [Threshold geometry](results.md#matrix-memory) → [order and receiver](results.md#order) → [panel order](applications.md#panel-order) |
| When intermediate values can share a physical address | [Last read and next write](results.md#last-read) → [eight-tile convolution](applications.md#in-place-inverse) |
| How much a late choice can cost | [Fixed update](results.md#roundoff) → [optimal joint encoding](results.md#optimal-memory) → [shared activation comparison](applications.md#shared-activations) |
| Which hint to send before the choice | [Receiver and timing](results.md#public-hints) → [four-panel comparison](applications.md#panel-hints) |
| When the activation determines its own route | [Difference graph](results.md#activation-dependent-routing) → [cost of producing the hint](applications.md#activation-routing) |
| When data and comparison inputs should share a summary | [Directed margins](results.md#directed-margins) → [conditions for using the result](limitations.md) |
| When pairs agree but the group fails | [Joint compatibility](results.md#joint-compatibility) → [cycle witness](../notes/core/joint-compatibility-of-receiver-responses.pdf) |
| When a small summary cannot be updated in place | [Monotone receiver](results.md#monotone-receivers) → [ReLU and block sums](../notes/core/monotone-receivers-and-streaming-memory.pdf) |
| When ideal early information saves only a bounded number of bits | [Timing versus range](results.md#normalization-context) → [one RMSNorm coordinate](../notes/supporting/context-timing-and-normalized-reductions.pdf) |
| When keeping each row separately costs extra | [Decision directions](results.md#decision-directions) → [two rows and RMSNorm](../notes/core/shared-inputs-and-decision-directions.pdf) |
| When the number of visits to a group matters | [Cyclic reductions](results.md#cyclic-reductions) → [one versus two visits](../notes/supporting/memory-under-cyclic-reductions.pdf) |
| Which group to complete first | [Conditional dimension](results.md#conditional-order) → [proof and zero-score example](../notes/core/conditional-dimensions-and-input-order.pdf) |
| When accuracy cancels a benefit of grouping | [Resolution between visits](results.md#resolution-between-visits) → [two-group comparison](../notes/supporting/resolution-and-return-frequency.pdf) |
| When several counts can share one counter | [Terminal tolerances](results.md#parallel-counts) → [two-coordinate construction and lower bound](../notes/supporting/parallel-counting-and-tolerance.pdf) |
| How to tell which earlier inputs can share the current counter | [One residual test](results.md#one-residual-test) → [unfinished products and the additive control](../notes/supporting/memory-of-future-responses.pdf) |
| When constants still allow an order comparison | [Finite separation](results.md#finite-product-bounds) → [direct proof and rounding rules](../notes/supporting/finite-memory-bounds-for-open-products.pdf) |
| When two orders with the same cut ranks have different costs | [Quadratic decisions](results.md#quadratic-decisions) → [zero slopes and optimal ordering](../notes/core/quadratic-decisions-and-vanishing-slopes.pdf) |
| How to prove a memory cost for a new graph | [Motion of a decision boundary](results.md#moving-decision-boundaries) → [matrix norm, RMS and centered normalization](../notes/core/decision-boundaries-and-streaming-memory.pdf) |
| Can the controller still act on that answer? | [Commitment and fallback](results.md#commitment-and-fallback) → [late layout and accuracy](applications.md#matrix-decisions) |
| Where the argument stops | [Counterexamples and controls](limitations.md) → [three quantitative comparisons](../code/README.md) |
| What earlier work already supplies | [Foundations and closest approaches](../literature/README.md) → [paper records](../literature/README.md#paper-index) |

The [notes](../notes/README.md) contain derivations and sources. The
[experiment guide](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/comparisons.md)
connects related tests. The [manuscript](../publications/gemm-simulator-accuracy/README.md)
studies numerical differences in simulation. Agreement on that workload
alone cannot certify a new precision choice.
