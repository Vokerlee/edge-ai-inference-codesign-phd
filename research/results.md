# What the derivations establish

[Research map](README.md) · [Assumptions](foundations.md) · [Counterexamples](limitations.md)

These are statements from the linked derivations. Each row of the argument
has its own domain. A result about all deterministic encoders is stronger
than a result about a chosen arithmetic update. The links provide the
proofs for scrutiny. They do not certify publication priority.

## From an activation error budget to a lane graph

[Proof](../notes/core/from-an-activation-error-budget-to-a-lane-graph.pdf) · [TeX](../notes/core/from-an-activation-error-budget-to-a-lane-graph.tex) ·
[Access theorem](#when-one-output-determines-the-entire-digit-array) · [Exact-digit control](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/316aa069f8190b3352ec3ad2b51ff0585d7f221a/reports/statistics/2026-12-31-cyclic-issue/README.md)

At most h of L activation groups need a second digit, with
2h ≤ L. For the sum of group maximum errors E in code units,
0 ≤ E ≤ 3h, the design needs exactly L(1+h−floor(E/3)) links
to meet the reference deadlines. A cyclic graph suffices.
Constant 15 and 3 groups exclude every cheaper topology even
if the competitor changes the digit policy. This is a uniform
guarantee over the specified receiver family. A fixed nonlinear
reader can remove the obstruction.

## When one output determines the entire digit array

[Proof](../notes/core/when-one-output-determines-the-entire-digit-array.pdf) · [TeX](../notes/core/when-one-output-determines-the-entire-digit-array.tex) ·
[Slot theorem](#the-slot-cost-of-ordered-and-bypass-digit-issue) · [Design](applications.md#five-resident-groups-per-lane)

Assume one indexed write, independent ready jobs, arbitrary
exact accumulation, and compatible lanes without further
contention. When deletion of tasks preserves admissibility,
a schedule meeting the work and return bounds exists with
two live results for every tile if and only if every one-job
request of up to one tick of work fits. Match the short job
and independently a full tick of the large one. Issue only
the large tasks assigned to the remaining lanes. A two-lane
example fails without closure under deletion.

## The slot cost of ordered and bypass digit issue

[Proof](../notes/core/the-slot-cost-of-ordered-and-bypass-digit-issue.pdf) · [TeX](../notes/core/the-slot-cost-of-ordered-and-bypass-digit-issue.tex) ·
[Independent issue](#reordering-channel-groups-under-a-fixed-return-budget) · [Application](applications.md#when-a-pooled-array-can-replace-corrections)

A tile needs at least one tick per live destination and enough
ticks for all its digit tasks. With L interchangeable lanes the
larger bound is attained with b+1 slots if each job takes at most
bL tasks. This is sharp for b at least two and L at least four
with common opening and retirement order. Let the short result
pass the long one and two slots suffice for any positive sizes.
Pair each residual with a record on the opposite side of the
mean. Always include the existing carry. This extra condition
controls the number of live sums across successive pairs.

## Reordering channel groups under a fixed return budget

[Proof](../notes/core/reordering-channel-groups-under-a-fixed-return-budget.pdf) · [TeX](../notes/core/reordering-channel-groups-under-a-fixed-return-budget.tex) ·
[Independent issue](#a-common-digit-budget-and-independent-matrix-groups) · [Decoder comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/f867865ee68019f8675a3acb940c31ac3b05fb9a/reports/statistics/2026-12-31-grouped-digits/README.md)

With g independent groups taking one or two ticks per destination,
a common permutation with g entries per group always suffices.
Center padded work and apply the Steinitz bound in dimension g−1.
Seven cyclic triples need three slots even if order is free.
For eight signed W4 weights and unsigned U4 codes a known lower
endpoint reduces each partial sum to ten bits. Storing offsets
is a separate cost. This does not bound eight groups by three.

## A common digit budget and independent matrix groups

[Proof](../notes/core/a-common-digit-budget-and-independent-matrix-groups.pdf) · [TeX](../notes/core/a-common-digit-budget-and-independent-matrix-groups.tex) ·
[One result write](program/history/V1.md#v1-095)

The full-width dense digit count gives a work floor even with
perfect use of the additional correction multipliers. With
independent groups the count changes. The earliest start of
each group then depends on its preceding finish and the common
retirement that frees a reserved slot. A prefix inverse and a
suffix minimum give the exact depth to match every unlimited
prefix. Two equally loaded groups can need two slots or a
number growing with the length of the tile.

## The queue cost of intermittent activation visibility

[Proof](../notes/core/the-queue-cost-of-intermittent-activation-visibility.pdf) · [TeX](../notes/core/the-queue-cost-of-intermittent-activation-visibility.tex) ·
[Automata comparison](../literature/papers/2010-chatterjee-mean-payoff.md) ·
[Current-site penalty](program/history/V2.md#v2-249)

A shared controller can meet all separate leading times on a
fixed periodic family if a reachable joint cycle realizes each
minimum. This uses classical product and mean-cycle reasoning.
For the matrix and correction streams, eliminating the joint
states gives a capacity formula. The maximum deficit of visible
positions must include the residue of pending service. The
minimizing phase constructs a programmed schedule. Below the
required observation density no finite queue suffices.

## The cost of forgetting previous matrix panels

[Proof](../notes/core/the-cost-of-forgetting-previous-matrix-panels.pdf) · [TeX](../notes/core/the-cost-of-forgetting-previous-matrix-panels.tex) ·
[Ordered service](program/history/V2.md#v2-248) · [One write](program/history/V1.md#v1-095)

Compare an all-heavy stream with each possible phase of a sparse
stream having one heavy site in q. Offloading a heavy panel replaces
the second matrix issue by q correction ticks. With room for q + 1
ticks, a table seeing only the current operand and its position has
leading worst-case regret q(q−1)n / ((q+1)(q²+1)) over n panels.
The lower bound admits random tables and automatic waiting.
A balanced periodic table attains it. One stored bit or the next
label reduces the loss to a bounded term.

## When one result write can serve two compute paths

[Proof](../notes/core/when-one-result-write-can-serve-two-compute-paths.pdf) · [TeX](../notes/core/when-one-result-write-can-serve-two-compute-paths.tex) ·
[Ordered correction](program/history/V2.md#v2-248)

For each record take the latest ready time among the record
and its predecessors. The records satisfying these effective
times form a growing set closed under predecessors. Its count
and the available write slots determine the maximum departures
at every prefix, simultaneously. This prices live records
independently of a choice among eligible writes.

A correction delay bounded by B and one creation per tick give a
one-write implementation with B outstanding records. For m blocks
each starting with a B-tick correction and followed by B direct
panels, an ordered stream takes n + m ticks below B slots and
n + min(B,m) at or above B. This allows extra matrix work and
stalls. Independent destinations need just one slot for n + 1.

## The value of foresight when a matrix product can be repaired

[Proof](../notes/core/the-value-of-foresight-when-a-matrix-product-can-be-repaired.pdf) · [TeX](../notes/core/the-value-of-foresight-when-a-matrix-product-can-be-repaired.tex) ·
[Release](program/history/V5.md#v5-064) ·
[Classical scheduling step](../literature/papers/2021-cheriyan-late-jobs.md)

[Testing this choice on two decoders](applications.md#a-narrow-matrix-path-with-column-corrections) separates the value of preview from that of pending work.

On a fixed stream with one final join, any optimum can be matched
with no correction overrun. Reverse the stream and give each
candidate its correction length plus the displaced matrix tick.
This reduces full observation with unlimited pending work to
Moore–Hodgson. Finite capacity admits a separate exact recurrence.

A one-tick correction needs no preview. Even two possible positive
lengths, one and two, allow a worst-case loss of order n/(H+1)
on long streams with joins, n panels, fixed capacity of at least
four and visibility of the next H labels. The lower bound survives
randomization and a histogram for every pair of tiles.

## When a quantizer can release a matrix slot

[Proof](../notes/core/when-a-quantizer-can-release-a-matrix-slot.pdf) · [TeX](../notes/core/when-a-quantizer-can-release-a-matrix-slot.tex) ·
[Support](program/history/V1.md#v1-094)

When inactive results must finish on the first visit, each early
answer has its own late capacity. Allocate disjoint early symbols
by dividing the number of final records under that answer by its
remaining slots in message space and rounding up. Counting answers
also distinguishes the price of an immediate low product from
that of an incomplete product with one column correction.

## How a quantizer code changes the value of an early flag

[Proof](../notes/core/how-a-quantizer-code-changes-the-value-of-an-early-flag.pdf) · [TeX](../notes/core/how-a-quantizer-code-changes-the-value-of-an-early-flag.tex) ·
[First use](program/history/V2.md#v2-247)

A small exceptional class can require substantial state on a full
link. An unused code alters that conclusion. Allocate early messages
to each answer by two counts, its total population divided by late
capacity and its largest fixed-coarse class divided by retained
states. A contiguous arrangement is within one state of the
necessary test. This prices a quantizer guarantee independently
of observed activation frequencies.

## How a first matrix reader prices the rest of an activation

[Proof](../notes/core/how-a-first-matrix-reader-prices-the-rest-of-an-activation.pdf) · [TeX](../notes/core/how-a-first-matrix-reader-prices-the-rest-of-an-activation.tex) ·
[Matrix and gate examples](applications.md#one-early-flag-can-replace-a-refinement-store)

At a saturated link the first answer fixes a group of rows in a
decoder table. Connected components of the incidence graph count
how many columns each coarse input must reach. Consecutive runs
attain the count. One singleton preimage forces the entire refinement
state. A tolerance replaces it by a neighborhood count. The proof
permits arbitrary mixing of channels.

## The price of an extra late code for quantized outputs

[Proof](../notes/core/the-price-of-an-extra-late-code-for-quantized-outputs.pdf) · [TeX](../notes/core/the-price-of-an-extra-late-code-for-quantized-outputs.tex) ·
[Decision](applications.md#moving-one-bit-to-the-first-visit) ·
[Closest static model](../literature/papers/2002-hellerstein-indexability.md)

A late symbol labels an answer block. An early symbol selects an
offset. The state between visits selects a block within a cover
for that replay. Indexability is the established abstraction.
Neighboring ranges bound how many answers additional blocks can
introduce. A circular replacement attains the bound for a divisibility
class. Counting box incidences gives a converse even if a vector
code mixes every channel.

## State bounds from one shared activation map

[Proof](../notes/core/state-bounds-from-one-shared-activation-map.pdf) · [TeX](../notes/core/state-bounds-from-one-shared-activation-map.tex) ·
[Trained check](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/4d85ecde59321246e1299576905f43da68da2602/reports/statistics/2026-12-31-spatial-carry/README.md)

Visit the outputs and branch on distinct contributions from inputs not
yet assigned. All branches correspond to complete maps and all leaves
differ on an actual output. This supplies a joint state bound for
overlapping windows, including with a high plane fixed. A joint store
that must also recover that plane must allocate distinct labels to
different plane values. No fully varying late addition is required.

## The state price of a truncated activation across a matrix join

[Proof](../notes/core/the-state-price-of-a-truncated-activation-across-a-matrix-join.pdf) · [TeX](../notes/core/the-state-price-of-a-truncated-activation-across-a-matrix-join.tex) ·
[Width example](applications.md#when-two-carry-values-need-three-states)

At an exact two-stage join with a free late summand in a subgroup,
the first message identifies the output class. The second message
permutes the possible residuals within each class. Their permutations
force translated carry sets to align across the replay. A box count
over parity slices gives the joint optimum for independent odd-weight
pairs. Wider discarded fields admit a range test for separate groups.
This addresses a case outside [additive replay](#when-adaptive-replay-cannot-save-a-register).

## When adaptive replay cannot save a register

[Proof](../notes/core/when-adaptive-replay-cannot-save-a-register.pdf) · [TeX](../notes/core/when-adaptive-replay-cannot-save-a-register.tex) ·
[Packet decision](applications.md#which-activation-packet-to-reread)

Price each linear or modular replay by the remaining answer variation
and its intersection with the late contribution. One list must satisfy
both constraints, even if addresses can depend on retained data,
earlier replies and the new operand. The proof counts two types of
leaves of a replay decision tree and uses the [common-input
law](#the-exact-return-cost-of-a-shared-activation) for attainability.
It requires full inputs, exact addition and no free copy of the
early message at the sender.

## The exact return cost of a shared activation

[Proof](../notes/core/the-exact-return-cost-of-a-shared-activation.pdf) · [TeX](../notes/core/the-exact-return-cost-of-a-shared-activation.tex) ·
[Two examples](applications.md#when-shared-data-remove-or-require-memory)

For full independent private contributions and a tensor available
at every visit, add the digits indexing the output coset to the
[private minimum](#a-joint-minimum-for-return-traffic-and-retained-sums).
Unused slots carry this index. Conditional transcript entropy proves
the converse for nonlinear coding. The result gives a rank formula
for every pair of linear observations over a prime field. For more
general overlaps linear codes reduce exactly to a search over extensions
of the desired map. Conditional interval ranks alone can fail.

## When a bank assignment needs the next update

[Proof](../notes/core/when-a-bank-assignment-needs-the-next-update.pdf) · [TeX](../notes/core/when-a-bank-assignment-needs-the-next-update.tex) ·
[Physical replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/bc64237727f9ee4a17f05798957f7f5ca4de7c10/reports/statistics/2026-12-31-banked-inverse/README.md)

With one consumed and replaced word per bank, match successive
versions to bank colors over the whole trace. Balanced depths
are necessary and sufficient for all fully known traces. With
more names than banks, one future update suffices up to two
names per bank on average. Beyond that, two inaccessible names
in the same bank can be requested together after any long wait.
The threshold assumes no copy outside the current update and
free permutation of its outputs.

## Why a register port can change the order of a matrix inverse

[Proof](../notes/core/why-a-register-port-can-change-the-order-of-a-matrix-inverse.pdf) · [TeX](../notes/core/why-a-register-port-can-change-the-order-of-a-matrix-inverse.tex) ·
[Application](applications.md#one-fewer-word-without-a-wider-update)

Fix three register addresses and touch at most two per event. Under
two incidence conditions on five subgroups, a single departure is
impossible even with nonlinear encoding. At saturation an untouched
word must successively preserve incompatible classes of the sum.
Entropy bounds cover the spare code in a 16-bit word. This refines
[the calendar law](#a-joint-minimum-for-return-traffic-and-retained-sums),
which alone does not impose an access limit.

## A joint minimum for return traffic and retained sums

[Proof](../notes/core/a-joint-minimum-for-return-traffic-and-retained-sums.pdf) · [TeX](../notes/core/a-joint-minimum-for-return-traffic-and-retained-sums.tex) ·
[Program](applications.md#one-idle-panel-without-an-extra-register) · [One calendar](results.md#when-every-interval-bound-can-be-met-by-one-matrix-stream) · [Capacity](results.md#where-to-finish-a-spatial-inverse-at-a-given-port-width)

A longest path gives the minimum cumulative payload at every slot
of a modular reduction. Backward arcs subtract service counted twice
at overlapping intervals. The paired square has a closed optimum
over panel orders. Within its feasible region the traffic is
max(4, 8−m, 11−2m, 12−2m−c, 16−7m) for m retained words at rate c.
This uses independent pairs. The upper programs also work on
bounded products, where a different code might do better.

## Where to finish a spatial inverse at a given port width

[Proof](../notes/core/where-to-finish-a-spatial-inverse-at-a-given-port-width.pdf) · [TeX](../notes/core/where-to-finish-a-spatial-inverse-at-a-given-port-width.tex) ·
[Replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/076486b1c9c87125280dd73530173281ab83a0de/reports/statistics/2026-12-31-interval-return/README.md) · [Application](applications.md#one-return-word-per-column) · [Construction](results.md#when-every-interval-bound-can-be-met-by-one-matrix-stream)

In the independent field model any three of the paired events span
the four pixels. At service c words per lane and event from one half
to two, the optimal retained costs are max(8−6c, 4−2c) for arbitrary
records and max(8−6c, 4) for finished pixels. At or below two thirds,
both costs agree. The graph supplies the order. The physical replay
tests the programs at one word. It does not assume that trained
filters realize all independent pairs.

## When every interval bound can be met by one matrix stream

[Proof](../notes/core/when-every-interval-bound-can-be-met-by-one-matrix-stream.pdf) · [TeX](../notes/core/when-every-interval-bound-can-be-met-by-one-matrix-stream.tex) ·
[Paired inverse](applications.md#two-registers-before-a-spatial-return) · [General condition](program/COMPOSITION.md#joint-continuation-condition) · [Network baseline](../literature/papers/2014-appuswamy-linear-computation.md)

For independent contributions in known subgroups of a finite abelian
p-group, the least state after each slot is the largest excess of
interval log-image size over service among intervals ending there,
or zero if none is positive. One causal program attains all those
minima. Retain the subgroup directions that first overlap future
contributions and send the quotient. A nested chain gives one
choice for all future horizons. An interval of four consecutive
digits modulo eight shows why cardinalities alone fail outside
the subgroup premise.

## How many early bits remove a matrix direction

[Proof](../notes/core/how-many-early-bits-remove-a-matrix-direction.pdf) · [TeX](../notes/core/how-many-early-bits-remove-a-matrix-direction.tex) ·
[Packet decision](applications.md#sixty-one-bits-before-a-matrix-product) · [Window comparison](results.md#how-early-addresses-change-the-price-of-a-matrix-reduction) · [Mirror baseline](../literature/papers/2024-wei-t-mac.md)

Classify input rows by the early message. Every coordinate still free
to change independently identifies its matrix column. With four
centered odd levels, a class of maximum size at a given rank would
have only signed copies of its pivots. Such classes cannot partition
the alphabet at the counting bound because they contain too many
unit-magnitude rows. An extra bit suffices by sending a prefix up
to common sign. Two separate sign outputs admit a different grouping
at the same width, up to the unavoidable rank of the pair.

## How early addresses change the price of a matrix reduction

[Proof](../notes/core/how-early-addresses-change-the-price-of-a-matrix-reduction.pdf) · [TeX](../notes/core/how-early-addresses-change-the-price-of-a-matrix-reduction.tex) ·
[Application](applications.md#one-choice-per-window) · [Earlier feedback](results.md#how-early-mask-information-replaces-value-coding)

Fix a hint and keep independent position indicators on its route set.
Their values distinguish every route. Restricting unselected positions
to a common default per window recovers a full product count even
on a nonrectangular set. For the sum, only the normalized windows
and total minimum survive. Balancing the counts minimizes both
requirements and is attainable for equal whole buckets. An unknown
late projection can restore the full gather cost.

## How early mask information replaces value coding

[Proof](../notes/core/how-early-mask-information-replaces-value-coding.pdf) · [TeX](../notes/core/how-early-mask-information-replaces-value-coding.tex) ·
[No-feedback optimum](#an-exact-packet-count-for-late-masked-products)

Any menu of affine binary observations reduces to a table
of omitted suffix lengths. The number of choices needed
for an improvement grows with the number of readers.
Local order statistics suffice to identify a safe group.
For a 16-of-128 mask and tolerance two, four layouts can
omit at most 36 bits per channel. Exactly 32 already
attain the best whole packet count.

## An exact packet count for late masked products

[Proof](../notes/core/an-exact-packet-count-for-late-masked-products.pdf) · [TeX](../notes/core/an-exact-packet-count-for-late-masked-products.tex) ·
[Diameter bound](../literature/papers/2018-huang-hypercube-distance.md) ·
[Single-error code](../literature/papers/1950-hamming-codes.md)

A common record must answer all masks of a specified size.
The two directions of disagreement bound the sum of absolute
integer differences. A Gray path gives a binary diameter bound
for each channel, including when a record mixes all channels.
A nearest Hamming code on each low-plane group plus one
direction count attains the optimal number of 256-byte packets
at the worked geometry. For binary inputs the coding rate
matches the converse to a logarithmic term.

## When reusing a rounded pair changes the answer

[Proof](../notes/core/when-reusing-a-rounded-pair-changes-the-answer.pdf) · [TeX](../notes/core/when-reusing-a-rounded-pair-changes-the-answer.tex) ·
[Prior signed pairs](#when-one-rounded-branch-can-replace-another) ·
[Classical edge budget](../literature/papers/2024-kelly-independent-sets.md)

At integer source radius a, let r be its parity. For rounded
pair observations the exact masked-sum radius is (a − r)
times fractional independence plus r times independence.
The proof decomposes a feasible integer solution at its middle
level. This yields an optimal graph for every pair budget and
a concrete decoder. Even grids stop gaining after a fractional
matching covers the sites. Ternary inputs can benefit from
overlap and from nonlinear marking on the same observations.

## When one rounded branch can replace another

[Proof](../notes/core/when-one-rounded-branch-can-replace-another.pdf) · [TeX](../notes/core/when-one-rounded-branch-can-replace-another.tex) ·
[Adaptive information](../literature/papers/2025-krieg-noisy-nonlinear.md) ·
[Prior real bound](program/COMPOSITION.md#exact-minimax-loss-from-due-time-linear-summaries)

For signed singleton and pair projections on an integer box,
even-step rounding makes every indistinguishable difference
the sum of two inputs with zero observations. The same choice
of signs works around cycles. With a late residual covering
all rounding phases, the all-zero path gives a fixed schedule
matching the best adaptive worst-case cost. Exact coordinate
reads are allowed. Even one exact pair can break the argument.

For a bipartite graph of rounded sums, with m sites left after
exact reads, summary budget p and matching size v, the radius
in source bound units is m minus the least of p, v and floor(m/2).
A matching gives a decoder. Equal transfer prices can erase
the benefit of replacing exact reads.

## When an activation packet can stay unread

[Proof](../notes/core/when-an-activation-packet-can-stay-unread.pdf) · [TeX](../notes/core/when-an-activation-packet-can-stay-unread.tex) ·
[Trained replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/261407d63efca340a5503d18f6e680e3e9dbb0be/reports/statistics/2026-12-31-routed-value/README.md)

A packet carries the low pair of bits of 1024 values. For a
nonnegative normalized row, omitting packets of total mass at
most two thirds permits a unit error in the rounded average.
A subset sum places the same lower completion close to a tie for
every mask. This bounds what any selector can omit. Independent
channels can realize simultaneous challenges even for a decoder
that inspects values first. One rounding with the appropriate tie
parity suffices for the interval guarantee. The note also gives
a test for signed rows with bias and clipping.

## Which consumer orders need coded storage

[Proof](../notes/core/which-consumer-orders-need-coded-storage.pdf) · [TeX](../notes/core/which-consumer-orders-need-coded-storage.tex) ·
[One deadline](#a-port-decision-under-a-read-deadline) ·
[Common coefficients](../literature/papers/2003-koetter-network-coding.md)

When all read slots are tight, every delivered prefix must have
exactly its assigned number of cells fully supported inside it.
At each phase, cells entering the prefix must match distinct
newly due inputs. This condition is necessary for arbitrary codes
and sufficient over a large enough field. The same choice of
supports and coefficients has to work for **every** permitted order.
A phase can reuse values already delivered. Price this state too.

## A port decision under a read deadline

[Proof](../notes/core/a-port-decision-under-a-read-deadline.pdf) · [TeX](../notes/core/a-port-decision-under-a-read-deadline.tex) ·
[Region model](results.md#when-routed-attention-needs-split-addresses) · [Final reader](results.md#when-parity-cannot-hide-an-activation-bit)

For a fixed fast record and whole-word backing reads, take a
smallest determining set within a largest record class. Retain
its complement. This one placement matches or improves every
request time, assuming independent data and a common deadline
within each request. It yields an exact integer test for all
deadlines. A balanced randomized placement gives a sharp
minimax mean. The split design still wins on an all-route
deadline, but little in mean service on the selected geometry.

## When parity cannot hide an activation bit

[Proof](../notes/core/when-parity-cannot-hide-an-activation-bit.pdf) · [TeX](../notes/core/when-parity-cannot-hide-an-activation-bit.tex) ·
[Boolean comparison](../literature/papers/2019-sanyal-fourier.md) · [Routing](results.md#when-routed-attention-needs-split-addresses)

For a full bit cube and a fixed direction of monotonicity per
bit and output, a kernel support realizes the entire range
of that subcube. One choice of raw coordinates therefore
matches or improves every output diameter of a fixed binary
affine observation. This does not give a shared placement.
For the rounded average of 64 signed nibbles, exact output needs
256 bits while one code of tolerance needs 160. For routed
attention a single fine query per region set can still require
all values under cross-region bit parities or arbitrary
region-local functions. A different score profile admits a
six-bit local sum.

## When routed attention needs split addresses

[Proof](../notes/core/when-routed-attention-needs-split-addresses.pdf) · [TeX](../notes/core/when-routed-attention-needs-split-addresses.tex) ·
[BiFormer operator](../literature/papers/2023-zhu-biformer.md)

For any even number of requested regions, half the bandwidth
per store and a complete request family, a smallest determining
set bounds how much arbitrary retention can replace whole-word
replay. A parity placement with split addresses attains half
the total size for odd region lengths of at least three words
with three fast banks. Even lengths need no such change.
The proof gives exact service times at equal capacity, a lower
bound against full-word repacking and a finite key construction
exposing every selected value through a rounded attention output.
That construction requires a read decision based on coarse routing.
A program waiting for fine scores can defeat the witness.

## Which addresses can replace activation storage

[Proof](../notes/core/which-addresses-can-replace-activation-storage.pdf) · [TeX](../notes/core/which-addresses-can-replace-activation-storage.tex) ·
[Bucket access](../literature/papers/2004-ishai-batch.md) · [XOR memory](../literature/papers/2012-laforest-xor.md)

For a late pair with one original packet and one fast packet
of bandwidth, assign up to two fast bank numbers to each site.
Minimize the total number assigned subject to at least two
distinct numbers on every edge. This gives the exact storage
in half packets for arbitrary codes, even allowing both fast
addresses to depend on the backing reply. A simultaneous
schedule realizes the minimum with copies and XOR. A coupled
backing address, raw retention alone or just two fast banks
each restore twice the vertex cover size. Unlimited banks give
twice the fractional cover. The theorem includes bank depth
constraints and the cost of extra backing rows under fixed
addresses.

## When one mask bit replaces a column shift

[Proof](../notes/core/when-one-mask-bit-replaces-a-column-shift.pdf) · [TeX](../notes/core/when-one-mask-bit-replaces-a-column-shift.tex) ·
[Validity control](../literature/papers/2017-uhrig-validity.md)

A late choice of which of four projected samples to omit
makes all four distinguishable through a single rounded result
and the late bias. The rank of the stacked future spatial maps
bounds the required record on integer boxes. For one column
a complete tile needs at least ten ordinary byte-dot issues.
Even joint nonlinear decoding within eight specified columns
can still require nine. Shifting the partial sum reaches eight.
There is no demand to deliver particular transformed dots.
One bit of the choice before issue also permits eight ordinary
issues. Free mixing of all 128 columns and free recomputation
can bypass the bound.

## A cold service bound for a shifted column

[Proof](../notes/core/a-cold-service-bound-for-a-shifted-column.pdf) · [TeX](../notes/core/a-cold-service-bound-for-a-shifted-column.tex) ·
[Replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/2132a3c7caf28e83819ffea6aeda3c103c91432e/reports/statistics/2026-12-30-square-service/README.md)

A single 15-bit shift after product 128 and a signed unpack
deliver the square in 134715 modeled ticks through the final
byte. At identical square coding the single-direction linear
program needs at least 147462 issues. This comparison allows
arbitrary local byte functions within groups of fourteen input
channels on one trained bank or unrestricted channel fields
shared across nine. Consecutive group ranks and sparse
peak markers supply the same response span as formal taps.
Changing to rectangles of at most eighteen input sites and
other admissible scale decisions leaves a floor of 147457 issues.
The result does not price all nonlinear decoders.

## Two Winograd sums in one word

[Proof](../notes/core/two-winograd-sums-in-one-word.pdf) · [TeX](../notes/core/two-winograd-sums-in-one-word.tex) ·
[Linear decoder limit](#a-linear-penalty-for-local-convolution-fields)

Change the prefix of a 256-product reduction after 128 products.
The other half still adds its products unmodified. At symmetric
peaks six and seven for activations and weights, a small Winograd
square permits two spatial sums in one 32-bit word. Pair an interior
point with a corner by unequal ranges. Pair opposite mixed points by
their common parity. Before the inverse, recover both residues modulo
98,303. At least 32 bits are necessary for this per-column interface
even with a bank-dependent common pairing. This does not lower-bound
an arbitrary code for the four final outputs.

## A linear penalty for local convolution fields

[Proof](../notes/core/a-linear-penalty-for-local-convolution-fields.pdf) · [TeX](../notes/core/a-linear-penalty-for-local-convolution-fields.tex) ·
[Rectangular tiling](#a-convolution-connection-after-rectangular-retiling)

Nine directions with twice the channel count in slots per direction
miss at least a quarter of the channel count in response dimension
on one square. To make those dimensions available from other tiles
requires relations among their output spaces. Charging the loss of
separation and the slots needed for assistance gives at least
9 + 1/2920 issues per square, uniformly in the channel count.

The mixed rectangular case under the same activation contract
costs at least 9/4 + 1/327052 issues per output. This excludes
a vanishing gap, but the explicit constant is far below a useful
performance estimate.

## A convolution connection after rectangular retiling

[Proof](../notes/core/a-convolution-connection-after-rectangular-retiling.pdf) · [TeX](../notes/core/a-convolution-connection-after-rectangular-retiling.tex) ·
[Fixed strip](#the-exact-cost-of-a-local-convolution-strip)

Four outputs need eighteen input sites on a line and sixteen
in a square. Under an eighteen-site limit, the compiler may mix
all legal rectangular shapes. A two-by-two square still needs at
least nine matrix returns after quotienting by any one output
direction. A shared decoder could in principle amortize a lost
direction across the whole image. Bounding the tap forms of slots
outside each square and the ranks of the remaining directions
excludes equality for the joint program.

With the earlier dyadic activation tolerance and rounded reader,
a static rectangular partition and arbitrary global scale selection
still require **more** than nine local issues per four outputs
on average below the four-unit floor. Two-window fields suffice
at nine. The proof does not claim ten for the best joint tiling.

## Signed feedback and the precision of a retained record

[Proof](../notes/core/signed-feedback-and-retained-precision.pdf) · [TeX](../notes/core/signed-feedback-and-retained-precision.tex) ·
[External control](#reusing-one-rounded-record-through-gated-updates)

Let a bounded state feed both update logits. Require every incoming
state and retained-record error box to map back inside the state
box at every common scaling down to zero. The open gate and the
first-order inequality near closure decide this implication exactly.
No minimum opening is needed. The near-closure test keeps the sign
of the feedback rather than summing its absolute effects.

For affine logits, sort at most one breakpoint per neighbor. The
resulting quadratic tests yield a convex width allocation. With
a reset the check is still finite but may need exponential search.
Free common drives and arbitrary incoming errors make this a
sufficient test for a restricted graph, with no converse for its
reachable trajectories.

## Reusing one rounded record through gated updates

[Proof](../notes/core/reusing-one-error-through-gated-updates.pdf) · [TeX](../notes/core/reusing-one-error-through-gated-updates.tex) ·
[One use](#joint-precision-for-a-recurrent-stereo-update)

A context value is rounded once. At every use it shifts the same two
logits. Given external control signals, the surviving weight of each
candidate changes by a ratio that decreases with age. Comparing upper
tails of these ratios gives the exact worst state deviation over all
horizons. With a gate shift alone the first-order sensitivity in a
unit interval rises from 1/4 to 1/e. With both shifts present even
the smaller one matters for the uniform guarantee. A scalar feedback
example defeats every small-error bound based on the record alone.

## Joint precision for a recurrent stereo update

[Proof](../notes/core/joint-precision-for-a-recurrent-stereo-update.pdf) · [TeX](../notes/core/joint-precision-for-a-recurrent-stereo-update.tex) ·
[Stereo application](applications.md#retained-context-for-a-stereo-update) · [Final-output principle](results.md#the-memory-cost-of-moving-sensitivity)

The worst one-step distance between two records reduces to the largest
difference of products of two sigmoids. Inside a factor of two in
normalized logit changes, an interior extremum controls the error.
Outside it, the larger change alone determines the bound. This gives
a test on the joint result of two convolutions, with a separate
extension for reset perturbations.

For the specified ranges and interval of tolerances an unrestricted
decoder needs eight bits for one pair. Two four-bit uniform centres
suffice. Adding the marginal bounds would certify only ten bits
with that class of bins. The comparison concerns proof tightness.
Future logits are unrestricted and the recurrent inputs are matched.

## The memory cost of moving sensitivity

[Proof](../notes/core/the-memory-cost-of-moving-sensitivity.pdf) · [TeX](../notes/core/the-memory-cost-of-moving-sensitivity.tex) ·
[Sixty-four values and seven thresholds](applications.md#when-three-early-bits-replace-thirty-retained-bits) · [Interface control](results.md#when-activation-errors-meet-again)

Stack the final responses still possible at the cut. For ordered
scalar responses the longest compatible intervals give an exact
number of labels, even for joint coding. For a finite piecewise
affine response curve the high-resolution cost uses the length of
the image, counting retraced segments once. In the monotone case
this integrates the largest active sensitivity at each input.

In a family of shifted residual gates the exact finite cost depends
on how much of the sensitive range moves. No hidden code is imposed.
An early tag groups the remaining functions. A dense residual product
still excludes the original width, while identical sensitive regions
remove the extra cost. A real application must identify the late
information and the alternatives to retaining these activations.

## When activation errors meet again

[Proof](../notes/core/when-activation-errors-meet-again.pdf) · [TeX](../notes/core/when-activation-errors-meet-again.tex) ·
[A storage decision](applications.md#when-a-skip-changes-the-value-of-a-bit) · [Common execution](program/COMPOSITION.md#joint-continuation-condition)

For a fixed affine output, collect the fine coefficient and the
sum of all coarse coefficients of each independent scalar. Centred
replay changes its exact worst radius by half the difference between
the absolute combined coefficient and the larger individual magnitude.
Coarse-only uses agree. A fine branch can change the sign of the
difference. A clipped receiver need not preserve even coarse-only equality.

A triangular family of positive mixtures forces an exact joint
state count for all affine guarantees under a common output grid
per branch and an exact fine code. Even one nonzero integer projection
of those mixtures excludes the bare fine record unless all alignment
places are available. If the branch interface can be fused away the
argument no longer establishes this cost.

## Zero-preserving replay at a matrix input

[Proof](../notes/core/zero-preserving-replay-at-a-matrix-input.pdf) · [TeX](../notes/core/zero-preserving-replay-at-a-matrix-input.tex) ·
[Nine-group calculation](applications.md#one-binary-choice-per-group)

After discarded residues, an all-ones operand vector forces a unique
correction vector for each scale tuple under upward ties. Distinct
vectors count the necessary and sufficient side messages. Parity
rank can force every shift to be distinguished even under preassigned
local tie directions. A zero group can suppress its contribution.

Moving the cut before alignment permits one binary group decision,
preserves every zero lane and needs no row correction. An exact label
count separates capacity from ease of decoding. All options meet the
same worst row bound on a product domain. Direct code equality and
a downstream error guarantee are separate requirements.

## Activation replay and matrix discrepancy

[Proof](../notes/core/activation-replay-and-matrix-discrepancy.pdf) · [TeX](../notes/core/activation-replay-and-matrix-discrepancy.tex) ·
[Effect on a reduction](applications.md#tie-control-on-a-common-reduction)

For delayed dyadic rounding with no spare bit, the smallest uniform
per-lane tolerance is two thirds of the requested step. Insisting on
a nearest fine code raises it to three quarters. At a row-normalized
matrix, the best fixed tie directions instead give one half plus the
sign discrepancy divided by twice the step ratio. At ratio two, joint
choices give one quarter plus half the hereditary discrepancy. The
proof holds for arbitrary encoding at the fixed record capacity with
a full product domain and the stated individual error guarantee.

A precomputed row offset centres the independent errors. The direct
worst bound survives, but exact codes, exact zero and comparable
error on images need separate arguments.

## The reach of a shared activation scale

[Proof](../notes/core/the-reach-of-a-shared-activation-scale.pdf) · [TeX](../notes/core/the-reach-of-a-shared-activation-scale.tex) ·
[Decoder comparison](applications.md#u4-scales-on-shared-decoder-lines)

Join sites reduced together and weight each edge by the number of
alignment bits. With shared codes, the finest feasible exponent at a
site is the largest peak exponent less path distance. With imperfect
visibility, each missing pair also imposes a worst-case floor at the
committing site. That floor propagates through the same graph, even
to a fully informed neighbor. The construction gives necessary and
sufficient observation pairs for a specified excess step on the full
product domain. Fixed summaries and correlated fields admit a separate
graph on observation classes.

A consumer-specific record breaks the propagation. One additional
scalar bit suffices to round directly at any coarser dyadic step and
can be necessary for two requests. All statements fix a full-field
shift interface. Changing weights, splitting the sum, allowing
approximation or changing the target can change the decision.

## Storage and selective reads of a shared activation

[Proof](../notes/core/storage-and-selective-reads-of-a-shared-activation.pdf) · [TeX](../notes/core/storage-and-selective-reads-of-a-shared-activation.tex) ·
[Port comparison](applications.md#choosing-a-read-layout-for-overlapping-scales) · [Storage costs](#how-storage-pooling-changes-the-placement-of-matrix-work)

With a minimum-width record, reading the local code at its
individual minimum forces every nontrivial coarser request to
read the whole word. Numbering the transition boundaries instead
meets every individual coarse minimum at the cost of a full local
read. The proof allows arbitrary scalar encoders and fixed masks.
For signed codes a separate product bound excludes two native-width
reads of the fine vector and the entire coarse profile even with
arbitrary joint packing. This second statement requires one common
coarse read.

## How storage pooling changes the placement of matrix work

[Proof](../notes/core/how-storage-pooling-changes-the-placement-of-matrix-work.pdf) · [TeX](../notes/core/how-storage-pooling-changes-the-placement-of-matrix-work.tex) ·
[Spatial decision](applications.md#one-stencil-and-two-memory-organizations) · [Early tags](#how-much-of-an-activation-scale-must-arrive-early) · [Cut precedent](../literature/papers/2022-he-aotautograd-cut.md)

The union of scalar transition boundaries counts all codes that a
retained site must answer. With dyadic scales even the integer
field width can be written as a union cost. A directed minimum
cut selects whole early projections and the remaining widths
jointly. When a base field cannot be reused, only simultaneous
fine and coarser requests incur an extension charge. A cut still
works for two adjacent levels. Three levels can encode vertex
cover on general incidence graphs. This does not imply hardness
for a regular convolution stencil.

## How much of an activation scale must arrive early?

[Proof](../notes/core/how-much-of-an-activation-scale-must-arrive-early.pdf) · [TeX](../notes/core/how-much-of-an-activation-scale-must-arrive-early.tex) ·
[Reduction example](applications.md#two-bits-after-the-maximum) · [Column bound](#column-multiplicities-and-one-pass-activation-quantization) · [Side information](../literature/papers/2024-charpenay-side-information-design.md)

Let T be the largest number of distinct scalar code lists across
the future scales in one announced tag class, restricted to values
that could already have arrived. For n entries the leading memory
cost is n log₂ T for all codes and for a family of sign matrices
with only O(n / log n) output bits. The proof permits adaptive
addresses. The least alphabet on each full-support input link of a
maximum tree counts constant runs of the tag, even with separate
encodings on different links.

## Column multiplicities and one-pass activation quantization

[Proof](../notes/core/column-multiplicities-and-one-pass-activation-quantization.pdf) · [TeX](../notes/core/column-multiplicities-and-one-pass-activation-quantization.tex) ·
[Finite comparison](applications.md#one-byte-before-four-bit-quantization) · [Adaptive reads](#one-output-bit-can-expose-a-hidden-normalization-histogram)

Let H be the entropy of column identities up to sign under a uniform
choice of input position. For a sign matrix of width n and polynomial
height with at least n ordered peak tests and an O(n) alphabet, exact
one-pass state is nH + O(n) bits and at least linear in n. Class
histograms attain the upper bound. Distinct test magnitudes label
columns. The remaining entries can shift one row across zero,
revealing the label even if the program chooses later addresses.
This gives a sufficient test for integer weights in a fixed order
when the suffix reaches the required shifts.

## A bounded replay store for a normalized decision

[Proof](../notes/core/a-bounded-replay-store-for-a-normalized-decision.pdf) · [TeX](../notes/core/a-bounded-replay-store-for-a-normalized-decision.tex) ·
[Stream audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/0cf400920ec55e75de1bec5e93d94ffd2431c9e7/reports/statistics/2026-12-30-range-replay/README.md) · [State and reads](#how-partial-replay-replaces-state-at-a-normalized-gate)

A 5,120-bit lane cannot decide the exact normalized bit online
without external state. A direct count and sum per range with an
uncapped packed log still needs at least 86,010 ticks in the worst
case. Limiting each log to half the input lets a single histogram
handle excess records. A link fits with 340 fields in 128 words.
The resulting [program](applications.md#one-contrast-bit-per-plane)
uses 5,112 retained bits and at most 78,256 ticks. This separation
is against named programs and grants independent ports.

## How partial replay replaces state at a normalized gate

[Proof](../notes/core/how-partial-replay-replaces-state-at-a-normalized-gate.pdf) · [TeX](../notes/core/how-partial-replay-replaces-state-at-a-normalized-gate.tex) ·
[Placement decision](applications.md#high-field-placement-and-a-replay-budget)

For the exact binary gate with N codes from zero to K and R
additional raw probes, the retained bits scale up to logarithms
as the smaller of K and N/(R+1), in the growing regime. A page
per active interval stores arrivals until it fills. One path can
straddle the final mean. The lower bound encodes independent
trial counts with identical high fields and allows adaptive reads
of the hidden digits. Raw placement cannot carry a free low-bit
statistic. The work state includes all directory information.

## How a decision margin prices one-pass normalization

[Proof](../notes/core/how-a-decision-margin-prices-one-pass-normalization.pdf) · [TeX](../notes/core/how-a-decision-margin-prices-one-pass-normalization.tex) ·
[One gate versus all queries](applications.md#when-a-gate-allows-a-decision-margin) ·
[One-median control](../literature/papers/2023-huang-small-dimensional-coresets.md) ·
[Dyadic control](../literature/papers/2004-shrivastava-qdigest.md)

Up to logarithmic factors the one-pass bit cost for a balanced
threshold gate is the minimum of length, code range and the
inverse square root of the tolerated margin. Merge dyadic counts
and sums using a running lower estimate of the absolute deviation.
The matching exponent in the lower bound uses one mean fixed
by the graph, one bit and no restriction to weighted subsets.
The construction allows adaptive reads but excludes revisits.

## One output bit can expose a hidden normalization histogram

[Proof](../notes/core/one-output-bit-can-expose-a-hidden-normalization-histogram.pdf) · [TeX](../notes/core/one-output-bit-can-expose-a-hidden-normalization-histogram.tex) ·
[Eight-bit input](applications.md#one-output-bit-at-two-thresholds) ·
[Exact projection](#storage-after-fusing-normalization-with-an-arbitrary-projection)

Project an absolute-deviation normalized vector on any balanced
sign row. For threshold zero the denominator disappears. For one
half it takes histogram-order memory even with adaptive reads,
early exit and arbitrary records. Reflecting the prefix on unused
addresses sets the mean. Opposite-sign pairs set the comparison
without moving that mean. Different histograms can then force
different output bits without ties. The separation is finite but
the guaranteed margin can shrink as length and range grow.

## Storage after fusing normalization with an arbitrary projection

[Proof](../notes/core/storage-after-fusing-normalization-with-an-arbitrary-projection.pdf) · [TeX](../notes/core/storage-after-fusing-normalization-with-an-arbitrary-projection.tex) ·
[Width regimes](applications.md#one-scalar-or-a-broad-normalized-projection) ·
[Statistic alone](#the-storage-cost-of-a-centre-computed-by-the-graph)

Let R be the logarithm of the number of possible centred products
and H that of the number of input histograms. When only the final
normalized product is visible, the absolute-deviation path costs
order R + H bits and the squared path order R + log(NK), for
length N and codes 0 through K. This holds for every nonzero
centred matrix and static order in the stated range. Equal-total
suffix changes identify the hidden mean and denominator from one
row. The bounds permit general coding and do not price transitions.

## The storage cost of a centre computed by the graph

[Proof](../notes/core/the-storage-cost-of-a-center-computed-by-the-graph.pdf) · [TeX](../notes/core/the-storage-cost-of-a-center-computed-by-the-graph.tex) ·
[Eight-bit reduction](applications.md#the-price-of-replacing-a-square-root) ·
[Application source](../literature/papers/2020-lin-integer-transformer.md)

For a prefix with a given sum, attainable means form a grid. The
absolute deviation requires individual counts only in the open
interval of possible means and two count-and-sum summaries outside.
Every difference in this record has a witnessing suffix. The interval
shrinks, allowing joint updates. For a fixed continuous polynomial
on each side of zero, the peak information for the mean and centred
sum has logarithmic size in length times range if the pieces coincide.
Otherwise it has the order of the logarithm of the number of histograms.
The lower bound uses the graph's own means. It also covers absolute
deviation alone at the specified middle cuts.

## When bit packing removes a matrix port advantage

[Proof](../notes/core/when-bit-packing-removes-a-matrix-port-advantage.pdf) · [TeX](../notes/core/when-bit-packing-removes-a-matrix-port-advantage.tex) ·
[Packet comparison](applications.md#ordinary-bit-assembly-at-the-projection-cut) ·
[Classical detection](../literature/papers/1964-lindstrom-detecting-matrices.md)

For three projected ReLU sums, replace each linear pair return by
an arbitrary function of two input coordinates. With words at least
as wide as a source and activations of two through thirteen bits,
splitting raw fields over stars is optimal. A tree cannot save a
word at equal width. With spare bits, varying an exterior partner
identifies each unmatched input. Even the permitted permutations of
complete pairs leave too many distinct records for a smaller tree.
This proof does not assume that the full raw input can be recovered.

## Which matrix panels can be compressed before a rectified sum?

[Proof](../notes/core/which-matrix-panels-can-be-compressed-before-a-rectified-sum.pdf) · [TeX](../notes/core/which-matrix-panels-can-be-compressed-before-a-rectified-sum.tex) ·
[Equal weights](applications.md#a-single-bias-changes-a-paired-port-budget)

The inputs now precede a fixed matrix. The final sum as a function
of its late threshold reveals the second moment. This excludes
every non-null collision with slack in all coordinates. For a
two-input linear port every saved return corresponds to a tree with
an admissible integer displacement. Disjoint trees compose exactly.
At full column rank, a chain attains the optimum except for possible
shorter trees when the activation span is a power of the coefficient
limit. Only the columns of the inverse Gram matrix can supply those
exceptional directions. For ordinary unsigned and symmetric signed
bit ranges the exceptional pairs reduce to disjoint stars.

## When a sum of rectifiers requires every matrix response

[Proof](../notes/core/when-a-sum-of-rectifiers-requires-every-matrix-response.pdf) · [TeX](../notes/core/when-a-sum-of-rectifiers-requires-every-matrix-response.tex) ·
[Port example](applications.md#encoding-before-or-after-the-return-store) ·
[Streaming principle](../literature/papers/2015-roughgarden-streaming-communication.md)

A branch subtracts a sum of late codes and rectifies the result.
The network sees only a weighted sum. With full independent late
inputs, the exact record consists of weighted histograms grouped by
identical late supports. On a full cube of at least three levels an
affine record must still distinguish all inputs. A collision and
one translated copy would disagree across a rectifier threshold.
A tree of two-input returns then saves one return only when the
coefficient products can exceed the code span. Chains attain the
bound. This is a finite-box result with no free reread.

## Pricing recomputation and live returns in a shared convolution

[Proof](../notes/core/pricing-recomputation-and-live-returns-in-a-shared-convolution.pdf) · [TeX](../notes/core/pricing-recomputation-and-live-returns-in-a-shared-convolution.tex) ·
[Independent replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/81bdfea807186750bf91f8cc3d43b57b95488645/reports/statistics/2026-12-30-dilation-return-store/README.md)

With common input-site scales and two product vectors per issue,
a shared tap saves one issue for two odd requests. At side 12d,
local matching, path visits and two live returns give four exposed
choices per residue class. The pairs and intersite transfers are
(64, 0), (92, 28), (98, 46) and (100, 56). Local triangle prices
and a congestion argument rule out a better net benefit at any
nonnegative transfer price. Full pairing in raster order needs
exactly 12d² + d live return vectors. This compares one-visit
plans with explicit product retention. Compression, fusing the
consumer or changing the input access contract requires a new bound.

## When a whole layer beats the projection grid

[Proof](../notes/core/when-a-whole-layer-beats-the-projection-grid.pdf) · [TeX](../notes/core/when-a-whole-layer-beats-the-projection-grid.tex) ·
[Frozen predictions and replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/07a9eb1bfe3f8780d43961a2a5617daf5592a050/reports/statistics/2026-12-30-shared-dilation/README.md) · [Filter source](../literature/papers/2019-huang-ksac.md)

In a shared three-branch convolution at rates d, 2d and 3d a
nine-by-nine projection grid fits only with a spatial span of
8d+1. At d = 6 on 65 by 65, 36 output-disjoint complete groups
guarantee at most 324 saved issues in total if the rest stays
independent. Equal-step centre pairs guarantee 841 without changing
the codes. Withdraw the need for the grid mechanism in this comparison.

A separate gain on one aligned tap admits a fixed placement. On each
axis of length between 5d and 12d, reserve one position per parity in
each residue class and place rate 2d around the gaps. Rate 3d fills
the cross of gaps. All odd requests in the two larger branches
get distinct odd partners at the first rate, optimal for disjoint
cross-branch pairs sharing one tap. The [finite check](applications.md#finite-map-controls-for-a-shared-dilation-filter)
rejects extrapolation to all sizes or to identical output bytes.

## When a finite filter panel forces the operand code

[Proof](../notes/core/when-a-finite-filter-panel-forces-the-operand-code.pdf) · [TeX](../notes/core/when-a-finite-filter-panel-forces-the-operand-code.tex) ·
[Trained panel](applications.md#what-a-shared-program-on-nine-trained-banks-must-keep) · [Prior rank record](https://github.com/Vokerlee/tensor-inference-experiments/blob/110bc537f7f997c5c034bc04ec9f4b8eb6e844ce/reports/statistics/2026-12-30-grouped-banks/README.md)

Let each weight slot use an arbitrary four-bit vector across the
available filters. At a tight issue budget the surviving fields
must give bases of specified response spaces. With full rank, a
central field that mixes two thirteen-valued independent inputs
needs at least 25 values. A field that isolates the correction
needs even more. A common program cannot stay at four bits.

To force the exact [width and peak count](results.md#the-activation-width-needed-to-benefit-from-shared-returns)
it suffices that the only nonzero four-bit vectors in the row
span be signed original rows. Unit filters and an orthogonal
sign panel give a certificate with fewer than three times the
number of coefficients. The square identity fails this second
test. No uniqueness is claimed for surplus fields.

## The activation width needed to benefit from shared returns

[Proof](../notes/core/the-activation-width-needed-to-benefit-from-shared-returns.pdf) · [TeX](../notes/core/the-activation-width-needed-to-benefit-from-shared-returns.tex) ·
[Allocation example](applications.md#choosing-the-width-of-individual-matrix-slots) · [Routing control](results.md#when-one-accumulator-beats-every-disjoint-pairing)

At two levels, two opposed stars with no equal diagonal force
the independent issue count on an odd grid even with all links
when every activation field has at most sixteen values. A four-bit
integer linear form on the full weight box can only select one
coordinate up to sign. Removing a return at each active leaf leaves
a private and a common code to be combined. Their joint responses
require at least nineteen values. Even two fields that must cancel
at a second destination cannot do that work with sixteen.

On the cyclic graph with 2b−1 links per row, guaranteeing b saved
issues forces one correction with at least 24b+1 states per
channel. The exact peak wide-lane count with free placement is
ceil(2C/(m−2b+1)). This separates storing four-bit inputs, using
four-bit products and widening a subset of slots. The bound fixes
the receiver, weight domain, admissible step labels and locality.

## When one accumulator beats every disjoint pairing

[Proof](../notes/core/when-one-accumulator-beats-every-disjoint-pairing.pdf) · [TeX](../notes/core/when-one-accumulator-beats-every-disjoint-pairing.tex) ·
[Seven positions](applications.md#pricing-a-running-accumulator-on-seven-position-projections) · [Disjoint control](results.md#shared-activations-and-the-links-needed-for-paired-projections)

A centre shares one input with each leaf. Eliminate one mixed return
per participating leaf, reserve slots for private variations and
unshared central positions, then count the remaining filter directions
in a quotient space. The cost is exact for partially tied filters and
one common shared position at the leaves. With independent central
filters even perfect agreement of codes saves nothing. With aligned
weights one final correction can serve a whole group.

On odd m by m grids, 5 ≤ m ≤ 21, allow arbitrary overlapping links
between row and column requests. One star plus pairs suffices for
optimal worst-case savings. With two available levels a target b
between two and (m−1)/2 needs exactly m(2b−1) enabled links and
2b−1 mixed issues at worst. One and three levels have no advantage
over pairs. The proof uses local signed-byte fields, linear filter
forms, routing by steps and a late byte reader. It leaves service
and narrow input fields open.

## Shared activations and the links needed for paired projections

[Proof](../notes/core/shared-activations-and-the-links-needed-for-paired-projections.pdf) · [TeX](../notes/core/shared-activations-and-the-links-needed-for-paired-projections.tex) ·
[Graph comparison](applications.md#a-path-with-two-different-pairing-guarantees)

A request reads m = 2h+1 vectors and can share one source with a
permitted partner. The controller chooses a legal scale, then the
scale vector alone selects arbitrary singleton and pair programs.
Local fields feed 2C signed-byte products per issue. A byte reader
with a late bias identifies independent variations even at unequal
steps. One pair saves exactly one issue if the steps agree, zero
otherwise. The best worst case is (h+1) issues per request less
the smallest maximum matching on equal labels obtainable by taking
maxima on the sources.

The [incidence operation](../literature/papers/2014-sebastian-morphological-filtering.md)
and [bipartite cover theorem](../literature/papers/1931-konig-graphs-matrices.md)
are established tools. The numerical witnesses restrict which labels
the adversary can force. In bipartite graphs the saving is the fewest
requests to delete so sources can expose the rest in at most K
independent layers, where K depends on the allowed activation error.
Returns cannot cross groups. The proof does not price buffering or
ensure the worst case is typical.

## When retaining activations can hide weight delivery

[Proof](../notes/core/when-retaining-activations-can-hide-weight-delivery.pdf) · [TeX](../notes/core/when-retaining-activations-can-hide-weight-delivery.tex) ·
[Weight service replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f0acdef3b3802cf5f290075ebe751b823d287248/reports/statistics/2026-12-30-weight-arrivals/README.md)

A known activation trace frees H(k) input ticks before k. The matrix
starts reading W distinct weight words at T. With two single-access
banks of sizes W−b and b, b ≤ W/2, and no forwarding, the exact extra
delay is max(0, W−2b−H(T), W−H(T+W−1)). The source supplies a new
word to the opposite bank for a later read. Alternating these writes
attains both limits. A single bank with forwarding instead needs
max(0, W−H(T+W)). Under optional retention of equal-sized raw records
one placement can maximize both useful hit prefixes.

## How scale tags can replace activation access

[Proof](../notes/core/how-scale-tags-can-replace-activation-access.pdf) · [TeX](../notes/core/how-scale-tags-can-replace-activation-access.tex) ·
[Fixed program](#the-exact-cost-of-a-local-convolution-strip) ·
[Error requirement](#when-activation-accuracy-forces-a-connection-before-multiplication)

Allow whole-program dispatch between a ten-issue local strip and
an eighteen-issue equal-step pair at vertical separation up to two.
At absolute floor below one, every seven strips in a column admit
a pair. The exact worst cost on n strips is 10n − 2 floor(n/7).
With only adjacent pairs the divisor becomes eight. As the error
floor reaches one, two and four the two-row divisors fall to five,
three and two. The proof supplies actual images forcing the labels
even if the scale policy can read every window. Match consecutive
equal labels when the gap permits. Unresolved data must remain
available until dispatch. This is a minimax result for the specified
programs, not for every possible conditional kernel.

## The exact cost of a local convolution strip

[Proof](../notes/core/the-exact-cost-of-a-local-convolution-strip.pdf) · [TeX](../notes/core/the-exact-cost-of-a-local-convolution-strip.tex) ·
[Executable coefficient check](https://github.com/Vokerlee/tensor-inference-experiments/blob/154e2117df55680a52c4da9c38de6ffda292e3a3/reports/statistics/2026-12-30-local-strip/README.md)

A whole return sums 2C byte products per output channel for C input
channels. With fixed linear decoding and one strip per activation
field, n independent four-output strips need exactly 10n issues.
The domain must include activation peak six and weight peak seven,
and can extend to peak eight for both. At the smaller peaks paired
fields attain 9n for even n. The [direct sum](#when-output-sharing-cannot-replace-input-mixing)
supplies the lower bound. Three different six-point grids attain it.
For row-wise interpolation without factor mixing the proof also
excludes ten issues at the exact scalar minimum. The exclusion of
nine issues allows arbitrary changes of basis and nonlinear local fields.

## When a channel mask costs one matrix issue

[Proof](../notes/core/when-a-channel-mask-costs-one-matrix-issue.pdf) · [TeX](../notes/core/when-a-channel-mask-costs-one-matrix-issue.tex) ·
[Block terms](../literature/papers/2018-domanov-multilinear-decomposition.md) ·
[Direct sums](../literature/papers/2019-buczynski-rank-additivity.md)

For each channel, mix b rows by an invertible matrix before projecting.
The ordinary rank per output channel is bL for L input channels.
With unrestricted linear forms, b groups of L products suffice.
On an independent integer cube of radius 64 through 127 the same b
issues suffice precisely when all channel matrices have the same set
of column lines. At equality the activation functions have unique linear
coordinates. The byte diameter permits only signed copies of individual
inputs up to constant offsets. An extra line then forces at least one
further issue per request by the [direct-sum bound](#when-output-sharing-cannot-replace-input-mixing).
Grouping by line attains that cost when there is just one extra line.

## When activation accuracy forces a connection before multiplication

[Proof](../notes/core/when-activation-accuracy-forces-a-connection-before-multiplication.pdf) · [TeX](../notes/core/when-activation-accuracy-forces-a-connection-before-multiplication.tex) ·
[Window test](#when-overlapping-quantized-windows-act-as-independent-requests) · [Trained groups](#how-many-trained-filters-can-replace-universal-tap-tests) · [Direct sum](#when-output-sharing-cannot-replace-input-mixing)

Let the error for each reconstructed input be at most the larger of
a relative fraction of the window peak and an absolute floor. For
relative fractions in [1/7, 2/11), an absolute floor below four
forces a cross-window field to reach nine issues per strip under
the stated byte program. Entries 22 and 4 inside one window and
48 outside it force complementary scales for every admissible
controller. Independent probes and the two-tie reader then give
at least ten local issues. At four, a single scale and vertical
pairing attain nine locally. This is a threshold for the specified
activation contract, without any task quality assumption.

## How many trained filters can replace universal tap tests

[Proof](../notes/core/how-many-trained-filters-can-replace-universal-tap-tests.pdf) · [TeX](../notes/core/how-many-trained-filters-can-replace-universal-tap-tests.tex) ·
[Grouped certificates](https://github.com/Vokerlee/tensor-inference-experiments/blob/110bc537f7f997c5c034bc04ec9f4b8eb6e844ce/reports/statistics/2026-12-30-grouped-banks/README.md) · [Reader test](#when-overlapping-quantized-windows-act-as-independent-requests)

For a fixed partition into channel groups of c inputs and a common
input program across k banks, stack the known filter tests on each
group. Full rank on 9c columns suffices. Probes supported on at
most 22 fine scalars preserve the byte obstruction without saturating
the reader. One fixed bank with unrestricted free input processing
instead permits eight issues per strip by hiding the convolution
in the field generator.

## When overlapping quantized windows act as independent requests

[Proof](../notes/core/when-overlapping-quantized-windows-act-as-independent-requests.pdf) · [TeX](../notes/core/when-overlapping-quantized-windows-act-as-independent-requests.tex) ·
[Independent requests](#when-output-sharing-cannot-replace-input-mixing) · [Receiver](applications.md#a-dense-image-and-one-late-conditioning-byte)

Force all windows outside a target to change scale by altering its
complement. If some available scale hides each adjacent fine value
change, arbitrary local functions are identified up to constants on
the fine cube. Inclusion handles nested windows. A cut visible at
every scale supplies a cancelling bit on an overlap. The converse
uses monotone quantizers and locally visible scales. This is stronger
than an affine rank test on the observations, but requires that the
program work across scale maps.

## When output sharing cannot replace input mixing

[Proof](../notes/core/when-output-sharing-cannot-replace-input-mixing.pdf) · [TeX](../notes/core/when-output-sharing-cannot-replace-input-mixing.tex) ·
[Individual obstruction](#when-two-requests-fit-a-byte-program-that-one-cannot) · [Decision](program/derivations/mixing-strip-requests.md)

Suppose each independent response span fills an integer number of
issues. Test each request at that minimum, allowing arbitrary weight
forms and centred activation features. Count one more issue per
failed test. This bound survives arbitrary joint linear decoding,
even when private directions carry products from other requests.
The proof projects away directions and counts relations in the
remaining output spaces. Saturation requires two independent shared
directions per obstruction. It does not add penalties beyond the
first, or cover activation features that change on two input axes.

## Retaining a strip advantage through the last output bit

[Proof](../notes/core/retaining-a-strip-advantage-through-the-last-output-bit.pdf) · [TeX](../notes/core/retaining-a-strip-advantage-through-the-last-output-bit.tex) ·
[Joint basis](#when-two-requests-fit-a-byte-program-that-one-cannot) · [Service](applications.md#serving-two-strips-through-the-sink)

For complete groups of 128 independent pairs, the first profitable
group count is 29 under the proved threshold. The finite path includes
a cold load, five forward and four inverse lanes, two local banks on
each side and a final lossless store. A 24-bit buffer prevents a
capacity violation. A 17-bit store prevents a sink bottleneck.
The receiver must support that layout. The number of groups,
availability of inputs and reader precision all matter.

## When three short products fit the resident weights

[Proof](../notes/core/when-three-short-products-fit-the-resident-weights.pdf) · [TeX](../notes/core/when-three-short-products-fit-the-resident-weights.tex) ·
[Prior code](../literature/papers/2017-dutta-short-dot.md) · [Decision](program/derivations/mixing-strip-requests.md)

Short-Dot supplies the static construction. With one ordinary sum
per issue, unchanged weight rows and universally integral features,
slot saturation forces every coordinate to use one pair of directions.
Their inverses force two classes to admit a common sum or difference
polarity. This condition is also sufficient. On a signed byte port
the extra negative code permits one endpoint orientation per class.
The converse excludes parity-specific shortcuts, digit extraction
and extra relations among weight rows.

## When two requests fit a byte program that one cannot

[Proof](../notes/core/when-two-requests-fit-a-byte-program-that-one-cannot.pdf) · [TeX](../notes/core/when-two-requests-fit-a-byte-program-that-one-cannot.tex) ·
[Decision](program/derivations/mixing-strip-requests.md) · [Application](applications.md#two-requests-on-one-byte-interface)

A single four-output strip would need coefficient sum at least
23 to reach nine issues, even with pooled channel slots. A pair
uses six common points and differences of coefficient sum 20.
At activation peak six and tap peak seven this achieves 18 joint
issues against at least 20 for separate programs. The result
also holds on the ten [rank-certified banks](#shared-port-without-channel-quotas)
for exact response and channel-local features. The two-strip
program requires mixing even before the matrix.

## Extra products under bounded matrix operands

[Proof](../notes/core/extra-products-under-bounded-matrix-operands.pdf) · [TeX](../notes/core/extra-products-under-bounded-matrix-operands.tex) ·
[Application](applications.md#when-extra-products-cannot-be-amortized)

Subtract adjacent entries that must coincide in a convolution
response. The rank of the resulting violations is at most the
extra product count. A finite set of tap ratios limits the space
of exact responses the program can recover at low rank. For
bounded integer input forms a [minor](#a-byte-limit-on-arithmetic-minima-across-batched-strips)
also retains all but at most twelve roots per excess slot.
Consequently the excess grows at least linearly with the batch
for four outputs at peak 14. The longer-strip weight result
does not require linear activation features.

## A byte limit on arithmetic minima across batched strips

[Proof](../notes/core/a-byte-limit-on-arithmetic-minima-across-batched-strips.pdf) · [TeX](../notes/core/a-byte-limit-on-arithmetic-minima-across-batched-strips.tex) ·
[Application](applications.md#which-strip-costs-survive-byte-operands)

At the product minimum every slot belongs to a rational evaluation
point. Form a square polynomial matrix from selected dual activation
rows. Its determinant must retain the linear factors of every
omitted slot even when the features mix strips. Evaluating at the
imaginary unit prices their integer coefficient sums. For four
outputs a sum of at least 20 is necessary on one strip and at least
11 on any batch. The equality case at ten would force three slots
to pair within each strip. At six or more outputs the bound is 50.

## The exact exchange budget at minimum matrix work

[Proof](../notes/core/the-exact-exchange-budget-at-minimum-matrix-work.pdf) · [TeX](../notes/core/the-exact-exchange-budget-at-minimum-matrix-work.tex) ·
[Load example](applications.md#when-balancing-two-matrix-units-doubles-traffic) · [Subspace price](#the-cost-of-reconstructing-only-part-of-a-spatial-response)

On N independent strips of 2w outputs, one ordinary two-product
issue gives one direction. For a common 3 by 3 filter the two
minima are KN issues, K = 3(w + 1), and Nw linear messages at
this issue count. A load s on the left attains both precisely
when some integer r from 0 to N satisfies

    Kr − floor(3r/2) ≤ s ≤ Kr + floor(3(N−r)/2).

At minimum work the input basis forces point evaluations. The
nonendpoint directions span both halves. Equality in the traffic
bound partitions their strip amplitudes, leaving only endpoint
freedom. Mixing two strips realizes three endpoint issues.
On a full rectangle two taps cannot share a direction at that
product minimum, so the strip rule cannot simply be extrapolated.

## The cost of reconstructing only part of a spatial response

[Proof](../notes/core/the-cost-of-reconstructing-only-part-of-a-spatial-response.pdf) · [TeX](../notes/core/the-cost-of-reconstructing-only-part-of-a-spatial-response.tex) ·
[Application](applications.md#when-two-spatial-readers-share-results)

For any linear subspace of tests on many rectangles, an ordinary
return pays at least the corresponding fraction of the full
projection bound. Restrict bivariate tests to a suitably chosen
curve, erase issues on the kernel and count products at successive
orders of divisibility. This strengthens the [full rectangle test](../notes/core/how-many-independent-returns-does-a-convolution-need.pdf).
It also bounds work after removing any subspace of incoming messages.
The proof permits new input forms and joint execution across tiles.

## Sharing raw sites across locally quantized windows

[Proof](../notes/core/sharing-raw-sites-across-locally-quantized-windows.pdf) · [TeX](../notes/core/sharing-raw-sites-across-locally-quantized-windows.tex) ·
[Application](applications.md#one-raster-through-the-last-scale) · [Decision](program/derivations/spatial-decision.md#what-survives-on-one-image)

Local scales can separate the logical uses of one site. Forward raw
values before rounding. For two readers with extra reads on the first
tile of each row, sum the extras only if their start phases coincide.
Otherwise charge the larger one. This source test assumes no other
prefetch. The construction also prices local conversion, delayed skip,
banking and scale delivery for a proposed residual operation.

## When accuracy forces a loss of window reuse

[Proof](../notes/core/when-accuracy-forces-a-loss-of-window-reuse.pdf) · [TeX](../notes/core/when-accuracy-forces-a-loss-of-window-reuse.tex) ·
[Two uses of the threshold](applications.md#when-a-common-scale-is-too-coarse) · [Fixed-map filtering](../notes/core/window-dependent-quantization-and-minimal-filtering.pdf)

For a symmetric integer code peak D and largest ratio R of consecutive
allowed dyadic scales, the least worst error divided by local peak is
R/(2D+R), with endpoints one and the largest required step. The selector
compares peaks with thresholds and may clip. Private coordinates force
different scales throughout a family of shared-site probes for any
admissible policy. This changes a count conditional on a prescribed
map into a minimum over scale policies.

## Identifying overlapping patches through final residual codes

[Proof](../notes/core/identifying-overlapping-patches-through-final-residual-codes.pdf) · [TeX](../notes/core/identifying-overlapping-patches-through-final-residual-codes.tex) ·
[Seven-bank test](applications.md#when-clipping-preserves-the-overlap-bound)

Keep each scale active with a private input. In the shared image, move
the skip symmetrically while compensating its tap, pin an integer
rounding tie, and exchange independent physical unit controls.
A 129-unit change fixes the only possible common slope. A separate
adjacent-bin test identifies the skip itself. Four small scalar
probes then recover individual coefficients of the overlapping
logical patches, including modulo 65535 or a binary word of at
least 16 bits. Fractional or approximate agreement is outside
this result.

## How local quantization changes spatial reuse

[Proof](../notes/core/how-local-quantization-changes-spatial-reuse.pdf) · [TeX](../notes/core/how-local-quantization-changes-spatial-reuse.tex) ·
[Continuous-image case](applications.md#one-continuous-image-with-four-local-scales)

Given the selected scale map, each window needs a site where no
smaller scale constrains the magnitude. With two channels available,
one can keep the peaks and vary any single scalar. For dyadic scales,
small inputs give a triangular response matrix with diagonal one.
At each site only codes from equal scales must coincide. A removal
rule gives the required number of levels. On n successive two-site
windows, full dimension can require floor(n/2)+1 levels despite
a two-color overlap graph. This is independence for affine tests,
without statistical independence.

## Choosing the matrix cut from the readers

[Proof](../notes/core/choosing-the-matrix-cut-from-the-readers.pdf) · [TeX](../notes/core/choosing-the-matrix-cut-from-the-readers.tex) ·
[Cell replay](applications.md#two-inward-reductions-on-one-return-port)

For a fixed two-arm partition, the largest long and short dot
lengths in the family constrain opposite ends of the interval of
feasible cuts. Delay adds a second upper bound. Its smallest feasible
long arm minimizes both latency and row delays. An interval can be empty
even if each graph fits alone. Two weight contexts suffice at a sweep
length equal to the column count with matched skew and a dedicated
load stream.

## When recoding cannot replace the last bit

[Proof](../notes/core/when-recoding-cannot-replace-the-last-bit.pdf) · [TeX](../notes/core/when-recoding-cannot-replace-the-last-bit.tex) ·
[Allocation](applications.md#when-an-extra-stage-costs-more-than-a-bit)

For a 2k-bit adder carrying two residues modulo 2^k − 1, each
independent interval expands the previously reachable second residues
by its length minus one. The exact segment capacity is 2^k + 1
without a tag, or 2^(k+q) with q positive tag bits up to k.
The lower bound allows checkpoint codes to split one first residue
over several tags. Longest feasible segments minimize the number
of cuts for a fixed order. A last-product witness proves a separate
zero-bit obstruction for the coupled convolution panel without
assuming dense independent product intervals.

## Two spatial residues through one ordinary adder

[Proof](../notes/core/two-spatial-residues-through-one-ordinary-adder.pdf) · [TeX](../notes/core/two-spatial-residues-through-one-ordinary-adder.tex) ·
[Boundary design](applications.md#one-matrix-boundary-for-two-readers)

Translate the attainable suffix sums for each partial result around
the accumulator modulus. Positions may coincide only if their reader
labels agree. A weighted sum allows overlap. Two separately returned
residues force disjoint positions for distinct prefix residues even
when several raw suffixes have the same residue. In the 52-form panel,
pair terms on common activation and weight supports. Parity and a joint
magnitude bound then free one bit. A single bank of 90 filter witnesses
excludes one tag bit under any common pairing and arbitrary endpoints.

## When output tiles can share a scale obstruction

[Proof](../notes/core/when-output-tiles-can-share-a-scale-obstruction.pdf) · [TeX](../notes/core/when-output-tiles-can-share-a-scale-obstruction.tex) ·
[Output tile comparison](applications.md#four-output-tiles-with-independent-visit-orders)

The assignment argument needs independence only for the labels of
small tree components. With four groups of 112 and two input widths of
256, independence of any ten columns suffices. Integer row dominance
checks this on selected output rows without enumerating ten-element
sets. Under common inputs and gains, every certified set of tiles must
jointly cover the mask family, even if its pieces can be visited in any
order. Prefixing every tile with its own code program defeats the
concatenation argument.

## From scale configurations to panel visits

[Proof](../notes/core/from-scale-configurations-to-panel-visits.pdf) · [TeX](../notes/core/from-scale-configurations-to-panel-visits.tex) ·
[Bank comparison](applications.md#when-more-storage-separates-two-programs) ·
[Minimum catalogue](results.md#how-many-weight-configurations-serve-changing-activation-groups)

Each token links its two visits. Its edge length counts the cuts
across which its first answer must survive. Distinct pairs of visits
must cover the required configurations. Summing the shortest possible
lengths at each vertex gives a bound for any token permutation and
any legal assignment. A second bound prices the independent inputs
that the remaining visit cannot read.

With one token per nonempty binary mask, T tokens and B slots,
ordinary visits scale as T divided by the square root of B for B
between one and T. A fixed pair of internally scaled panels needs
one plus the ceiling of T/B visits. A trail attains equality between
the programs at B equal to one. The comparison assumes one panel at
a time and whole output-vector visits.

## How many weight configurations serve changing activation groups

[Proof](../notes/core/how-many-weight-configurations-serve-changing-activation-groups.pdf) · [TeX](../notes/core/how-many-weight-configurations-serve-changing-activation-groups.tex) ·
[Four quarters](applications.md#seven-configurations-and-six-matrices) ·
[Accumulator control](results.md#a-scale-change-inside-an-integer-accumulator)

For twice h equal groups of signed byte codes and two reduction
chunks with less than a third of a group spare in each, a common
pair of matrices exists exactly when relative exponents stay fixed
inside each half of a common balanced partition. Arbitrary unary
recoding and channel reassignment cannot improve this decision.
The threshold on spare positions is sharp.

Pairwise tests suffice for this family. A matching gives the exact
minimum cover of any set of binary scale masks. The full family's
joint configuration count grows as four to the power h, while the
minimum total number of independently selected matrices in two
banks grows as two to the power h. The deduction concerns the
number of prepared alternatives beyond familiar
[scale migration](../literature/papers/2023-xiao-smoothquant.md)
and [integer folding](../literature/papers/2026-kang-integer-exact-microscaling.md).

## A scale change inside an integer accumulator

[Proof](../notes/core/a-scale-change-inside-an-integer-accumulator.pdf) · [TeX](../notes/core/a-scale-change-inside-an-integer-accumulator.tex) ·
[Physical alternatives](applications.md#one-integer-word-or-another-resident-panel) ·
[Relaxing the codes](results.md#the-price-of-relaxing-a-tiled-projection)

For an integer prefix and suffix with independent interval ranges,
partition the prefixes by remainder and auxiliary tag. Each nonempty
piece needs its own suffix interval. This gives an exact state test for
an ordinary modular adder. Counting all answers can miss a tag.

For a power of two, store the remainder above the shifted quotient.
Sign correction after the suffix recovers it. A doubled suffix needs
only a bit permutation and exclusive OR at the two boundaries when
the signed total fits. The inner multiplications and additions are
unchanged. This is a proposed integer datapath, without a clock estimate.

## The price of relaxing a tiled projection

[Proof](../notes/core/the-price-of-relaxing-a-tiled-projection.pdf) · [TeX](../notes/core/the-price-of-relaxing-a-tiled-projection.tex) ·
[Allocation example](applications.md#sixteen-low-bits-or-eight-channels) ·
[Exact tiling](results.md#the-exact-tiling-cost-of-two-changing-activation-scales)

For two relative scales separated by a factor two, the program may
keep a channel, coarsen it in one mode or remove it. Only full
channels count toward the overflow of a chunk type. A flexible channel
can move to any spare slot. Within this library the capacity test is
both necessary and sufficient under arbitrary unary recoding.

For several linear readers the sum of separate worst-case row errors
has an exact three-point price per action. A covering recurrence finds
the minimum over numerical changes and placements. With unchanged
reference weights a sorted list of marginal prices suffices. A change
of reference can make coarsening desirable even with spare capacity.
This objective differs from task quality and permits a different
worst input for each row.

## The exact tiling cost of two changing activation scales

[Proof](../notes/core/the-exact-tiling-cost-of-two-changing-activation-scales.pdf) · [TeX](../notes/core/the-exact-tiling-cost-of-two-changing-activation-scales.tex) ·
[Threshold example](applications.md#when-two-reduction-chunks-stop-fitting)

For two public modes and independent weight columns, assign one scalar
gain per partial vector. The relative change of group scale is a power
of two. If the code range can absorb it, one byte position per input
suffices. Otherwise the exact excess is the smallest overflow after
allocating whole chunks to groups. Double the overflow by selecting
between copies. This is optimal even against arbitrary reassignment of
individual positions and nonlinear unary recoding.

In the graph of the two assignments a tree can save one position.
Splitting vertices by proportional byte differences extracts an affine
subtree. The exponent of two along its edges forces each saving to use
a compatible chunk or a member of the other group. Rank deficiency
weakens the lower bound by at most twice the number of dependent columns.
The result assumes exact sums, stationary coefficients and a common
program across output tiles.

## The price of mixing stationary matrix results

[Proof](../notes/core/the-price-of-mixing-stationary-matrix-results.pdf) · [TeX](../notes/core/the-price-of-mixing-stationary-matrix-results.tex) ·
[Input alternative](applications.md#exchange-the-streams-before-the-product)

Full rank permits one resident matrix with affine recovery.
For an invertible target the two decoder columns of each returned
sum must be images of a common vector. Their minimum combined support
bounds even a factored decoder. Extra slots, additional source
connections, weight changes and more sums weaken the bound by a
dimension argument on the common subspace.

For a signed-byte sum and difference graph the sharp maximum over
modes is at least 4,224 dependencies for 128 outputs and 128 fixed
input slots. A balanced pair of decoders attains that minimum.
The bound counts dependencies before rounding, without counting
shared expressions as separate operations.

## Stationary matrix weights under live activation scales

[Proof](../notes/core/stationary-matrix-weights-under-live-activation-scales.pdf) · [TeX](../notes/core/stationary-matrix-weights-under-live-activation-scales.tex) ·
[Fixed peaks](#the-number-of-answers-on-a-broadcast-matrix-port) ·
[Vector alternative](applications.md#one-signed-addition-per-shared-coordinate)

For independent signed seven-bit codes, bounded dyadic scales, small integer
weights and an affine output stage, the exact stationary width is the least
rank of a stack of rescaled matrices. At original width, minimal column
dependencies determine the components of a difference-constraint test.
This permits a fixed matrix and a live choice of shifts when feasible.

For a constructed family with two panels, the sum of result count, extra
input slots, extra source connections and rank of the weight change must
be at least three times the shared width. All allocations on that boundary
are attainable in the stated class. The bound survives final integer
rounding. A separate proof excludes the saturated scalar implementation
even with mode-dependent permutations. It does not extend the whole
tradeoff to such permutations. Independent blocks also give an exact
count of effective weight configurations under a connection budget.

## The number of answers on a broadcast matrix port

[Proof](../notes/core/the-number-of-answers-on-a-broadcast-matrix-port.pdf) · [TeX](../notes/core/the-number-of-answers-on-a-broadcast-matrix-port.tex) ·
[Independent comparison](#joint-returns-for-independently-scaled-matrix-inputs) · [RGB transfer](applications.md#one-stream-for-the-rgb-columns)

When K integer symbols are broadcast to d columns with fixed weights,
the maximal number of attainable outputs has an exact leading coefficient
given by a volume over feasible weight directions. Finite correction
slots close the gap between a continuous image and an integer alphabet.
For d = 3 and signed bytes the finite upper bound is (32640K + 3)³/4.
This couples input traffic and the number of observable results, even
with arbitrary input recoding and joint decoding.

## Joint returns for independently scaled matrix inputs

[Proof](../notes/core/joint-returns-for-independently-scaled-matrix-inputs.pdf) · [TeX](../notes/core/joint-returns-for-independently-scaled-matrix-inputs.tex) ·
[Row control](#trading-scale-bits-for-one-pass-activation-storage) ·
[One input, four sums](applications.md#sharing-a-return-across-three-outputs)

Bound the number of distinguishable output vectors by the range of all
returned integers, allowing arbitrary shared decoding, recoding and
changes of weights. A three-output family needs exactly four 256-term
byte results at fixed peaks. Separate partial sums would use six.
A common multiplier or a small output tolerance can instead permit three.
A modular projection and a count of independent sets give a transferable
matrix test for unrepeated weights.

## Trading scale bits for one-pass activation storage

[Proof](../notes/core/trading-scale-bits-for-one-pass-activation-storage.pdf) · [TeX](../notes/core/trading-scale-bits-for-one-pass-activation-storage.tex) ·
[Fixed-list bound](#when-a-late-peak-forces-activation-storage) ·
[Choice by graph](applications.md#one-peak-or-two)

Split the error allowance between local rounding, level spacing and endpoint
coverage. For 64 integer detail triples, an eight-bit range and 13 levels fit
90 bytes and permit a single-pass producer with 320 bytes of data storage.
The tolerance is the peak divided by twelve. The previous fixed lists on
one odd grid fail at this storage budget even with unlimited arithmetic.

Two exact peaks with separate 12-level records also fit and require less
producer state. A row using both parts can have more possible answers than
one four-bit integer dot product. For unit-magnitude weights the minimum
additional row results are the minimum number of cut row supports over
legal balanced partitions, given exact recovery of this decoded packet.
This counts row results under a specified interface, not matrix issues.

## When a late peak forces activation storage

[Proof](../notes/core/when-a-late-peak-forces-activation-storage.pdf) · [TeX](../notes/core/when-a-late-peak-forces-activation-storage.tex) ·
[Known peak](#adaptive-range-selection-for-a-fixed-activation-packet) ·
[One-pass comparison](applications.md#late-peak-or-replay)

Allow the encoder to choose all labels, including clipping. Each independently
decoded triple has at most 2048 allowed signed odd triples scaled together.
Three missing labels and one anchor force the same scale under an absolute
error bound of one twelfth of the group peak. This makes any difference
across a moving threshold relevant. It costs over fifteen bits per prefix
scalar on a signed 16-bit grid. For real values, relaxing the bound by a
relative fraction d gives matching leading log₂(1/d) terms per free scalar.
A running power-of-two truncation attains the upper bound. Changing the
reconstruction family can remove the obstruction.

## Adaptive range selection for a fixed activation packet

[Proof](../notes/core/adaptive-range-selection-for-a-fixed-activation-packet.pdf) · [TeX](../notes/core/adaptive-range-selection-for-a-fixed-activation-packet.tex) ·
[Fixed scale](#a-filter-test-for-direct-magnitude-bit-packing) · [Storage example](applications.md#choosing-a-range-before-writing-the-skip)

For any downward closed set of allowed magnitudes, its minimal exclusions
give the smallest scale that admits every triple without clipping. A set of
252 magnitude triples retains the four-bit midpoint result on passing groups
and matches a twelve-level fallback otherwise. At peak 3/2 the maximum
error of one twelfth of the peak is minimax even with joint encoding under
the stated finite scale grid and common odd reconstruction levels.

Preserving this policy has a second price. With the peak known, at 63 of 64
sites a producer without replay must distinguish enough prefixes to require
802 bits. The entire group ends up in 720 bits. This second result requires
the specified decisions and does not follow from the error bound alone.

## A filter test for direct magnitude bit packing

[Proof](../notes/core/a-filter-test-for-direct-magnitude-bit-packing.pdf) · [TeX](../notes/core/a-filter-test-for-direct-magnitude-bit-packing.tex) ·
[Decoder options](applications.md#eliminating-the-detail-inverse-table) ·
[Capacity decision](#when-local-pairs-attain-the-aligned-storage-minimum)

In a centrally symmetric convex joint range with both maxima normalized
to one, two magnitudes cannot both exceed one half exactly when the
joint range is the unit diamond. On a full input box this requires
identical absolute weight profiles and agreement of signs on exactly
half the weight mass. Ordinary orthogonality is insufficient.

Apply the pair test to a set of readers. A clique permits one flag
position or none. With inward ties at midpoint cell boundaries one
position field can replace all their high magnitude bits. The three
Haar rows give the optimal 3p−1 field directly. A second construction
at four bits gives a table-free 21-bit pair.

## Relative score precision at equal linear rank

[Proof](../notes/core/relative-score-precision-at-equal-linear-rank.pdf) · [TeX](../notes/core/relative-score-precision-at-equal-linear-rank.tex) ·
[Widths](applications.md#when-relative-comparisons-cost-more) ·
[Hilbert metric](../literature/papers/2023-cohen-fausti-hilbert-probability.md) ·
[Equality condition](../literature/papers/2011-klain-brunn-minkowski-equality.md)

Compare the same n bounded logits at an absolute log-ratio
tolerance equal to their input interval length divided by 2 to
the power p. One reference and all pairs both have rank n−1.
One reference needs at most (n−1)p bits. For n at least three,
the full set needs at least (n−1)p+1. A volume equality would
require smaller copies of the oscillation ball to tile a larger
one. The tiling fails on a facet. This lower bound permits
inconsistent pair answers.

Balanced rounding of the centered scores gives a consistent
decoder. For fixed n it attains the all-pair lower bound once
p is sufficiently large. Its exact counts also give finite
examples. A requirement on a later value sum could be much weaker.

## Packet width from the joint range of linear readers

[Proof](../notes/core/packet-width-from-the-joint-range-of-linear-readers.pdf) · [TeX](../notes/core/packet-width-from-the-joint-range-of-linear-readers.tex) ·
[Four outputs](applications.md#identical-triples-different-packets) ·
[Classical volume identity](../literature/papers/2014-gover-zonotope-volume.md) ·
[Haar case](#minimum-record-widths-for-a-haar-detail-skip)

Normalize each independent row to unit absolute sum on a full
real input box. Let V be the volume fraction of the output cube
occupied by their joint range. With possibly different dyadic
per-output tolerances, a packet eventually saves exactly the
ceiling of −log₂ V minus one bits over separate midpoint fields
when V is below one. At V equal to one, or at least one half,
the separate fields already minimize bits at every precision.

A finite test compares the enlarged image volume with the next
strictly larger power of two. When it succeeds, indexing reachable
midpoint cells is optimal against arbitrary decoding. This proof
uses the oblique boundary at exact powers of two. It gives no
efficient indexing guarantee. A singular image or a restricted
set of input codes needs a different argument.

## When local pairs attain the aligned storage minimum

[Proof](../notes/core/when-local-pairs-attain-the-aligned-storage-minimum.pdf) · [TeX](../notes/core/when-local-pairs-attain-the-aligned-storage-minimum.tex) ·
[Stack decision](applications.md#when-a-generator-stack-fits) ·
[Label count](#minimum-record-widths-for-a-haar-detail-skip)

A row must distinguish every combination of reachable records at
one fixed header. Divide the logarithm of their count plus the
header bits by the unit size and round up. A local code that attains
this ceiling is optimal even against arbitrary whole-row packing.
For an alphabet just larger than a power of two, a two-bit tag can
identify the exceptional rank and leave enough space for its excess.
When neither rank is exceptional a one-bit tag suffices.

To minimize the use of pairing, sort the cost of the first unit
saved per row, then the full-unit costs. Prefix order is feasible
because each subsequent unit costs at least as much. Permitting
boundary sharing changes the allocation and the required reader.

## Minimum record widths for a Haar detail skip

[Proof](../notes/core/how-many-bits-must-cross-a-haar-detail-skip.pdf) · [TeX](../notes/core/how-many-bits-must-cross-a-haar-detail-skip.tex) ·
[Generator path](applications.md#saving-detail-planes-for-a-later-convolution) ·
[Earlier grid choice](#choosing-a-shared-grid-before-activation-rounding)

Take four real inputs in [−1, 1]. Each of three unnormalized Haar
details is a signed sum with two positive and two negative terms.
The attainable triples are exactly those with every pair of
magnitudes summing to at most four. The body has volume 128 and
sloping faces. A finite cover by boxes must exceed its volume.

At the error guaranteed by uniform p-bit midpoint inputs, for p at
least two, one fixed local field needs exactly 3p−1 bits. The lower
bound holds for arbitrary decoders. Indexing the attainable scalar
labels achieves it. It also holds with only a later band-separated
matrix request if nonnegative mixtures of absolute rows in all
three bands give the same nonzero block weights. The decoder may
then read all fields jointly. The encoder sees one block at a time
and uses a common width.

A signed grid with an exact zero has a different error budget.
At p at least four the minimum becomes 3p−2 bits. Whether its exact
labels fit depends on rounding ties. Supplying the coarse value too
under the midpoint contract instead requires at least 4p−3 bits.
The byte-source comparison is separate. Its eleven-bit decoder
can return four signed four-bit operands at a common scale.

## Choosing a shared grid before activation rounding

[Proof](../notes/core/choosing-a-shared-grid-before-activation-rounding.pdf) · [TeX](../notes/core/choosing-a-shared-grid-before-activation-rounding.tex) ·
[Packet and decoder](applications.md#paying-for-the-grid-choice) ·
[Classical lattice search](../literature/papers/1982-conway-sloane-lattice-decoding.md)

The input consists of independent odd integers from −255 to 255.
Fix the maximum absolute error in every matrix row at its uniform
four-bit midpoint bound. Share one choice between two nine-level
grids on eight channels. At each input the two distances add to
30. A comparison of their sums therefore bounds the selected total
by 120. The exact error of a row is 30 times the sum of its four
largest absolute weights per group, added over groups. This meets
the target precisely when each row has equal magnitudes within
each group.

For sign rows admitting a probability mixture whose second moment
is bounded above by 4/3 times the identity, independent scalar
labels require four bits per channel. Disjoint groups of scalar
intervals with optional exact signed sums require more than 55/16
bits per channel even with joint packing and arbitrary decoding.
The two grids take 27/8 including the selector. The proof combines
a count conditional on all labels with one price on row error.
It concerns the full byte box. The earlier [centered-input test](applications.md#pricing-the-six-qkv-records)
has a different source contract.

## What group statistics can recover after activation quantization

[Proof](../notes/core/what-group-statistics-can-recover-after-activation-quantization.pdf) · [TeX](../notes/core/what-group-statistics-can-recover-after-activation-quantization.tex) ·
[Packet decision](applications.md#can-group-sums-replace-one-activation-bit) ·
[Six records](applications.md#pricing-the-six-qkv-records) ·
[Reachable inputs](#the-price-of-rounding-a-centered-activation)

Fix a partition of the channels and supply labeled uniform prefixes.
Even the full multiset of discarded residuals in each group gives no
better worst row error than its sum. The exact error is the prefix
radius times the sum over groups of absolute deviations from a row
median in that group. Swapping the two extremes in pairs preserves
each multiset. The proof realizes both inputs at zero mean and a
fixed peak.

To test all partitions at once, price the rows nonnegatively. Give
channels nonnegative prices so that the sum for any pair does not
exceed the weighted absolute distance of their matrix columns.
Every channel outside a singleton group then contributes at least
its price in aggregate, multiplied by the radius. The allowed
errors set the total budget. A separate count of attainable sum
tuples prices exact sum transmission, even with joint encoding.

## The price of rounding a centered activation

[Proof](../notes/core/the-price-of-rounding-a-centered-activation.pdf) · [TeX](../notes/core/the-price-of-rounding-a-centered-activation.tex) ·
[Matched matrices](applications.md#one-sum-before-the-matrix) ·
[Known group sums](../notes/core/when-late-group-sums-replace-accumulator-bits.pdf) ·
[CentriQ](../literature/papers/2026-jovanovic-centriq.md)

Subtract the channel mean, scale to the current peak and round to
a symmetric grid of $q$ odd-integer codes in doubled units. For
$C\ge q/2+1$ channels every combination of signed prefix errors is
reachable under ordinary midpoint reconstruction if every channel
keeps at least one bit. This transfers the binary midpoint test.
It does not transfer a lower bound for all decoders.

Let $r_i$ be the radius of prefix cell $i$. For a row $w$ the best
possible maximum error relative to the fine dot product is

$$
\min_{\lambda}\left(\sum_i r_i |w_i-\lambda|+B|\lambda|\right).
$$

Here $B=C-2$ with the fine sum hidden and zero if it is supplied.
The decoder corrects the ordinary dot product by a weighted median
times the difference of the supplied sum (or zero) and the midpoint
sum. The matching proof constructs two centered vectors with
the same prefixes and an exact peak each. Equality needs the even
multiplicities and cell widths in the proof. The upper bound
requires no such multiplicities.

## When a mixture of output rows rules out bit savings

[Proof](../notes/core/when-a-mixture-of-output-rows-rules-out-bit-savings.pdf) · [TeX](../notes/core/when-a-mixture-of-output-rows-rules-out-bit-savings.tex) ·
[Examples](applications.md#choosing-precision-before-profiling) ·
[Six trained projections](applications.md#six-trained-projections) ·
[Multiple-output allocation](../literature/papers/2006-chan-multiple-output-wordlengths.md)

Fix the maximum absolute error of a uniform code in each output row
on a full integer input box. Normalize absolute coefficients to sum
to one in each row. If a mixture of these rows assigns positive
mass to every channel and the largest mass is at most twice the
smallest, no binary interval assignment saves bits. When a group
must share its precision, use its average mass per channel.

For arbitrary [independent packets](#when-a-common-reconstruction-costs-an-extra-bit)
the analogous threshold uses the two slopes of the finite label
cost around the reference. The continuous saving bound is the number
of channels times the relative entropy in bits from uniform channel
mass to the mixture. A positive fractional saving is realizable on
a sufficiently replicated rational graph with suitable packing.
A failed certificate does not guarantee a saving on the original
hardware. Repeating positions cannot replace channel replication.

## When a common reconstruction costs an extra bit

[Proof](../notes/core/when-a-common-reconstruction-costs-an-extra-bit.pdf) · [TeX](../notes/core/when-a-common-reconstruction-costs-an-extra-bit.tex) ·
[Strip calculation](applications.md#storage-before-direct-or-transformed-windows) ·
[Earlier fixed-prefix test](#precision-and-routing-at-a-vector-receiver)

An unknown next operation may request any specified affine row.
On a full product of integer input grids, if every row reads at
most one coordinate per independently encoded packet, no joint
nonlinear packet code can beat the best fixed scalar intervals.
For grid sizes $q_i$ and interval sizes $d_i$, packet labels
must accommodate the product of $\lceil q_i/d_i\rceil$.
The worst absolute error in row $a$ is at most half the sum
of $|w_{ai}|(d_i-1)$. The proof establishes simultaneous
necessity and sufficiency of this test over the choices of sizes.

When pairs of operands can share a packet, also specify what the
decoder must return. Suppose the requests include every raw coordinate
and a sum or difference on each edge. At tolerances from half a step
up to but excluding two thirds, the exact number of bits saved by
one common reconstructed tensor is the independence number of this
graph. For site-local encoders with the same saving at each site,
the test instead assigns sets of omitted channel bits that must be
disjoint at neighbors. A decoder specialized to individual responses
can beat the common bound when an edge needs only one sign.

## The matrix cost of a late attention correction

[Proof](../notes/core/the-matrix-cost-of-a-late-attention-correction.pdf) · [TeX](../notes/core/the-matrix-cost-of-a-late-attention-correction.tex) ·
[Service comparison](applications.md#window-length-and-correction-service) ·
[What the correction preserves](#the-price-of-repairing-a-shared-error)

A window of 49 tokens needs 28 integer digit profiles applied to
448 source channels. With 256 byte entries and 128 full dot outputs
per issue, each source issue touches at most five channels. At most
four can finish all profiles within one issue. Counting split channels
and their appearances gives an exact minimum of 100 issues with
profiles on the right, or 112 with a fixed label per lane.

Transposing the product takes 98 issues. At that count at most
three whole channels fit on one lane. At least 64 must split,
requiring at least 512 right vector writes, replicas included.
Keeping only one orientation throughout an issue sequence thus
has a price. With three channel vectors and two profiles on the
left in every issue, 84 lanes serve one orientation and 44 the
other. This gives the same 98 issues with 260 writes. The proof
states the divisibility conditions for other shapes. It does not
claim a minimum write count over arbitrary mixed schedules.

## The price of repairing a shared error

[Proof](../notes/core/the-price-of-repairing-a-shared-error.pdf) · [TeX](../notes/core/the-price-of-repairing-a-shared-error.tex) ·
[Attention construction and paired controls](applications.md#one-correction-across-queries) ·
[Earlier integer observation](#one-more-observation-of-the-value-matrix)

For any fixed linear space of output corrections, the optimal
reduction in squared error is the energy of the error projected
onto that space. A proposed correction loses the squared distance
to this projection. For a common correction across m sites the
optimum is their mean error and its gain is m times the squared
norm of that mean.

Suppose the optimal coefficients depend linearly on hidden source
variations near zero. The continuation is revealed after linear
measurements are taken. To guarantee any fixed positive fraction
of the best gain for all inputs, the measurement rows must span
the target rows of all possible continuations. Otherwise opposite
hidden variations need incompatible answers. The same observations
suffice for exact correction. If each feature can use only one
channel, sum the ranks separately. Shared profiles instead use
the joint row span across channels.

This rank statement needs a common real neighborhood for the
relative guarantee. Exact linear decoding needs only spanning
differences. Arbitrary decoding on finite inputs requires a
separate information argument. A later choice of any one of
n independent signs already forces n retained bits.

## Value delivery through attention

[Proof](../notes/core/value-delivery-through-attention.pdf) · [TeX](../notes/core/value-delivery-through-attention.tex) ·
[Trained test](applications.md#value-delivery-in-the-final-attention-stage) ·
[Single reader](#precision-and-routing-at-a-vector-receiver)

Keep the same attention weights in the reference and candidate.
Allow each head an arbitrary probability vector over independent
tokens. For one projected coordinate, sum the headwise peak
errors after the corresponding output columns. This is exact
when there are at least as many tokens as heads. Each head can
place all its mass on a different maximizing token. With scores
constrained by the inputs the sum remains an upper bound.

For whole-head panels sharing a subset of full input bytes,
a missing input costs its dense response through that head.
Select the largest combined costs within a panel. A recurrence
over the remaining head set then optimizes the partition.
The same construction at the value reader can give a different
decision. The denominator is the sum of dense peak magnitudes,
with separate maximizers for different coordinates.

## Precision and routing at a vector receiver

[Proof](../notes/core/precision-and-routing-at-a-vector-receiver.pdf) · [TeX](../notes/core/precision-and-routing-at-a-vector-receiver.tex) ·
[One-byte comparison](applications.md#one-byte-before-a-difference)

A matrix W feeds linear readers A. The implementation uses
a matrix Z with only the permitted connections. Independent
uniform input grids are centered at zero with radii R. Sending
fixed prefixes leaves bin radii r. Decode the bin midpoints.
The exact vector of coordinatewise worst absolute errors is

```
|A W| r + |A (W − Z)| (R − r)
```

where absolute values act on entries. The discarded low parts
and the bin midpoints can choose their extreme signs independently.
Even arbitrary additive code tables cannot beat the feasible
region of real gains on those connections. On the two extreme
bins each table is affine and its constant cannot improve the
worst error on a symmetric box. Real gain feasibility thus reduces
to a linear program. A restricted weight alphabet needs its own
attainability check.

Refining a code decreases its first charge but increases its
second. The sign of the change at each reader is determined by
the difference of the two absolute coefficients. With exact
individual rows the criterion recovers the single-site support
requirement. With cancellation a fixed partial computation can
lose accuracy as precision increases. An optional extra bit
never forces this loss.

## Weight residency and record lifetime

[Proof](../notes/core/weight-residency-for-retained-activations.pdf) · [TeX](../notes/core/weight-residency-for-retained-activations.tex) ·
[Bank and timing comparison](applications.md#when-two-weight-contexts-suffice) ·
[Support price](#joint-support-of-a-matrix-issue)

Each site visits fixed source and consumer panels once. A source
can leave a record for any subset of its compatible consumers.
There is no other transfer, order constraint or inter-site coding.
For each consumer subset X let N(X) contain all its possible sources.
With fixed positive record capacity, R resident weight panels suffice
for a bounded number of panel loads precisely when

```
|X| ≤ (R − 1) |N(X)| for every X.
```

Match consumers to R − 1 copies of each source. A source and its
assigned consumers can run on every site with one record. If the
assignment fails, every site must carry a live record across a change
of resident set. With m sites and D records this requires at least
ceil(m/D) changes. In a separate linear coding model a fixed run of
B saturated issues covering u inputs on a K-slot path needs at least
B max(0,u − K) initially available scalars. A capacity that suffices
for one site need not support a long stationary run.

## Joint support of a matrix issue

[Proof](../notes/core/joint-support-and-a-retained-activation-strip.pdf) · [TeX](../notes/core/joint-support-and-a-retained-activation-strip.tex) ·
[Retained input design](applications.md#reusing-one-strip-on-half-the-columns)

Consider a pointwise projection with exact results at m sites.
One scalar goes to one output reader. Each reader can decode
its own messages linearly across sites. A broadcast slot carries
a feature of one input channel. Assign d(j) lanes to each reader j.
At saturation the input slots required by that issue equal

```
sum over input channels c of max d(j) among readers j using c.
```

This is exact in the real model when the issue assignments
across the schedule give each reader m messages. Necessity follows
by isolating probes of one channel. For sufficiency, supply
one shared spatial row per repeat index in each issue. Choose
the rows so any m are independent. Every reader can reconstruct
its outputs. The construction need not fit a bounded code alphabet.

The price sums the union sizes of successive groups of readers
with at least one, two or more lanes. With two lanes all prices
follow from support sizes and pair overlaps. Larger groups may
require information missing even from **both** overlap matrices.

If a reader gets e extra messages beyond m, then for every input
it uses, its cumulative positive shortfall of available input
slots relative to its assigned lanes is at most e. This follows
by bounding the rank of the stacked messages. It can turn an
exclusion at saturation into a cost proportional to m.

## Common lane assignments

[Proof](../notes/supporting/common-assignments-and-pair-compatibility.pdf) · [TeX](../notes/supporting/common-assignments-and-pair-compatibility.tex) ·
[Trained comparison](applications.md#two-panels-before-pixel-shuffle)

An issue uses one output assignment across all input channels.
A test for two channels can retain a pair if **some** assignment
allows both to have low rank. The channels actually at low rank
form a clique. A coloring bounds their number, but every edge
can have a different witness.

This limitation persists for any fixed subset size p. For every
set of p input channels make a full group of output lanes whose
pointwise filters read exactly its complement. Every such set
can be idle together. No issue at saturation can leave more
than p inputs idle, since one reader already needs all the others.
The missing information is which readers can share an issue.
A bound retaining only the list of compatible subsets loses it.

## Filter incidence at saturation

[Proof](../notes/core/counting-filter-factors-before-pixel-shuffle.pdf) · [TeX](../notes/core/counting-filter-factors-before-pixel-shuffle.tex) ·
[Trained comparison](applications.md#two-panels-before-pixel-shuffle) ·
[Independent bases](#independent-column-routes)

Fix one issue and one input channel. Its activation features on
unit probes span a rational space. Within this space each scalar
sent to an output reader requires an independent multiple of
that reader's filter. Intersect the feature space and the product
spaces with the integer lattice before reducing modulo two.
The dimensions survive. Primitive filter divisibility survives
as well. This is a proof about rational slots computing exact
sums. It does not change the arithmetic used for inference.

Each nonzero binary vector has a block of bidegree at most (5,5).
Share the total degree of each distinct irreducible factor among
the readers whose filters contain it. A vector covers at most ten
units of this weight. Count vectors in the space of each input
channel, then charge the required dimensions to the shared port.
Adding capacities across a complete pair allows arbitrary reader
partitions. Independent prices for arbitrary schedules discard
the requirement that all channels serve the same assignments.

## Independent column routes

[Proof](../notes/core/independent-column-routes-and-shared-activation-slots.pdf) · [TeX](../notes/core/independent-column-routes-and-shared-activation-slots.tex) ·
[Two decisions](applications.md#steering-or-splitting) ·
[Shared route](#one-return-per-position)

At a saturated return port, each reader must receive a basis
of its spatial outputs. This permits grouping several lanes
for one reader in an issue. For each issue and input channel,
contract the reader filters with their individual dual rows.
The sum of the resulting column ranks over input channels
prices the common activation broadcast exactly over a field
with free feature generation.

The first coefficient of a polynomial product appears at the
sum of the first positions. Two readers can align those positions
in at most as many input channels as repeat a difference of their
filter offsets. Count coincident pairs and bound the number of
distinct first positions from below. This gives a width obstruction
without enumerating spatial bases. Translating polynomial variables
makes it apply even when the original filters are dense.

## Width at the clipped reader

[Proof](../notes/core/when-one-code-changes-the-matrix-width-decision.pdf) · [TeX](../notes/core/when-one-code-changes-the-matrix-width-decision.tex) ·
[Opposite decisions](applications.md#one-code-two-width-decisions) ·
[Earlier single-tile test](#position-dependent-affine-programs)

Use the unsaturated slice of the integer input box. Extending
it by rounding one free coordinate and taking a linear dual
splits each admissible affine change into a bounded gain along
the reference row and a residual. One absolute residual budget
covers all input channels and all spatial positions together.

If an ordinary program meets one issue per position, some nonzero
combination of positions sees at most one issue. For six readers
selecting the two outer rows of a 3×3 window, full convolution
bounds the singular values of their responses to this combination.
The aggregate rank lost at a narrow port costs a minimum residual
at the readers. Compare this with their common budget. Summing
norms over independent blocks before summing over channels keeps
the obstruction valid for arbitrary batch size. Positions and
blocks may be mixed by the competing affine map.

This is a sufficient test for the stated tap pattern and a shared
spatial direction. It does not estimate a task-level error tolerance.

## One return per position

[Proof](../notes/core/when-one-return-per-position-is-possible.pdf) · [TeX](../notes/core/when-one-return-per-position-is-possible.tex) ·
[Byte-port decision](applications.md#free-preparation-at-64-channels) ·
[Fixed preparation](#equal-activation-panels)

Allow arbitrary scalar features within each input group. One
issue sends its output vector in one common spatial direction.
At exactly as many issues as independent output positions,
the directions form a basis. For every candidate dual row,
sum the ranks of its responses to the input groups. The
least width at which affordable rows span is necessary and
sufficient over a field with free preparation.

For a valid convolution on free pixels, every nonzero dual
row has the same cost R, the sum of the tap matrix ranks.
If m origins have b independent window components, a port
with K slots needs at least m − b + ceil(bR/K) ordinary issues.
Eliminate m − b directions, leaving one normalized coordinate
on the first window of each component. Earlier taps enter
triangularly, preserving b copies of every group rank.
This allows arbitrary cross-component fusion and slot allocation.

At 128 channels and K = 256 the result does not exclude a tie
at 26 issues per independent block. Even **all** spatial rank
projections together admit a list of 25 directions built from
geometric progressions. They do not provide common coefficient
vectors for those directions. A proof must price that compatibility
or add a different constraint.

## Compiling shared column fields

[Proof](../notes/core/when-column-packets-replace-activation-tests.pdf) · [TeX](../notes/core/when-column-packets-replace-activation-tests.tex) ·
[Decision on TinyViT](applications.md#static-column-packets)

Normalize each partial by its weight divisor and offset the
result to start at zero. Pass its low bits individually.
Encode the high digits together. Within the Cartesian product of
the integer intervals, the product of high digit counts on each
bank must fit its group of fields. Setting all low bits to zero
proves necessity. Mixed radix gives a decoder. Correlated columns
can have a smaller true response set.

For pairs, intersect the legal edges across banks. Weight each edge
by the number of endpoints that would fail on their own. Maximum
weight matching minimizes the number still uncovered. For fixed
order, split at every possible last group and minimize the largest
group length using prefix solutions. Both controls keep the
[receiver](#one-pass-activation-threshold) unchanged.

## One-pass activation threshold

[Proof](../notes/core/how-much-activation-mass-fits-one-matrix-return.pdf) · [TeX](../notes/core/how-much-activation-mass-fits-one-matrix-return.tex) ·
[Independent projection test](applications.md#independent-fields-on-tinyvit)

At compile time sort the absolute weights of each column in each
bank. Fill them in descending order with activation magnitude up
to the code peak, stopping when the signed return would overflow.
The largest safe sum of absolute inputs, minimized over a panel,
is a threshold. Test each half of the activation once and reuse
both sums for every reader. Decompose a failed input into two
base-16 digits to retain exact W4/A8 dots.

For downward-closed tests of the two sums this rule is tight for
ordinary signed returns. After removing a common weight factor,
if the positive magnitudes include every level up to the maximum,
no independent encoders can raise the threshold. For a W4 half
with a unit magnitude and signed A8 inputs, missing levels leave
at most five units of improvement with 16-bit return fields.
The decoder has no side information beyond the choice of pass count.

Over the full signed box a static 16-bit field fits exactly when
the gcd-normalized sum of absolute W4 weights is at most 258.
This yields a test excluding some columns even with a separate
optimal balanced input permutation per column. Joint decoding of
several columns is a different interface.

## One layout for several projections

[Proof](../notes/core/when-several-projections-cannot-share-one-activation-layout.pdf) · [TeX](../notes/core/when-several-projections-cannot-share-one-activation-layout.tex) ·
[Decision](applications.md#choosing-a-return-for-several-projections) ·
[Single reader](#grouping-return-fields)

A producer writes a vector of 256 signed bytes into two equal banks.
Several projections read it. Each decoder receives one 16-bit field
per side and a late unit correction before shifting and clipping.
For a family of dense integer filters, the reachable rounding transitions
make two designated inputs of each column incompatible in one bank.
All readers fit a single placement exactly when the union graph has a
balanced two-coloring. Component orientations determine the balance.

Three full-column-rank projections can each admit a common placement
with either of the other two, yet every fixed placement conflicts on
at least 85 column uses across the three. With r swaps the minimum is
max(0, 85 − 2r). An unequal ownership of one return bit suffices per
conflict. This counts changes under isolated column decoding. Sharing
two columns, earlier control or one code of slack removes that need.

## Grouping return fields

[Proof](../notes/core/how-input-placement-sets-the-width-of-a-return-group.pdf) · [TeX](../notes/core/how-input-placement-sets-the-width-of-a-return-group.tex) ·
[Separate columns](#exchange-before-a-quantized-return)

For a late comparison covering all possible partial scores,
count the distinct partial **vectors** in each proposed group
on each side. The two counts must separately fit the two
messages. The same test applies to a fixed monotone quantizer
with a transition at zero if the opposite side can cancel
every partial vector. Scalar counts need not multiply.

A constructed dense 256 × 128 byte matrix has two 128-input
banks and one 16-bit return field per bank and column. The
decoder sees only its group. No communication between banks
is allowed. Arbitrary regrouping of output columns is free.

| Exact output required | Smallest maximum group, original placement | Best balanced input placement |
|---|---:|---:|
| Late comparison | 8 | 2 |
| Signed byte after floor shift by 0–4 bits and clipping | 8 | 2 |
| Same conversion with shift of at least 5 bits | 8 | 1 |

The two-field layout pairs equal and opposite columns within
the banks. The one-field layout exploits a common factor of
the weights in one bank and the threshold spacing. Changing
placement preserves the exact output within each row. Neither
placement is free if a shared producer fixes the order.
This is an existence result with repeated weight patterns.
It establishes no speedup or prevalence on trained weights.

## Unknown threshold radius

[Rule and proof](../notes/core/the-price-of-an-unknown-comparison-threshold.pdf) · [TeX](../notes/core/the-price-of-an-unknown-comparison-threshold.tex) ·
[Two-way control](#exchange-before-a-quantized-return) · [Coding comparison](program/derivations/cooperative-return-comparison.md)

Let two partials independently span the integers from −M to M.
Each encoder returns a word with W possible values. The shared
consumer needs an exact comparison with any integer threshold
in [−h,h], chosen after encoding, with 0 ≤ h ≤ M.
Independent encoders need W ≥ 2M+1. One internal bit suffices
exactly when W ≥ M+h+1. It selects an offset. The second
encoder clips its shifted word. Adding the two words preserves
every required decision without exposing the internal bit.

Use the union of threshold sets for a late reader choice
on a common input domain. With M = 65024 and 16-bit words,
even and odd thresholds in [−512,512] separately need one
internal bit each. Their union needs two. For an interval
the last one-bit radius is 511. This result uses a fixed
partition and complete support. A peak alone does not
establish the lower bound. Sparse thresholds can cost less.

## Exchange before a quantized return

[Proof and encoding](../notes/core/how-a-late-reader-changes-the-link-between-matrix-halves.pdf) · [TeX](../notes/core/how-a-late-reader-changes-the-link-between-matrix-halves.tex) ·
[Two-block control](#array-shape-and-input-reuse)

Suppose two matrix halves consume disjoint input groups and
must each return a 16-bit field per column before the next row.
A signed floor shift with clipping can need a low bit from
one partial sum to the other. The construction permits any
balanced assignment of raw inputs for the lower bound. Letting
the output differ by one code removes the need to exchange.

A fixed sign and a comparison with an independent late score
each return one decision bit. Only the latter must distinguish
all partial values when the opposite input is fixed at zero.
It can require a link in both directions. Exchanging a middle
digit and a low bit simultaneously suffices in the example.
The consumer recovers the full sum by a change of radix.

These are constructed integer graphs. The bounds apply per
column with fixed fields and no other reader path. Giving
one block two issues can restore throughput by alternating
rows, at the price of later delivery, storage and weight access.
The proposal establishes a functional tradeoff. Wiring cost,
clock rate and the workload's latency requirement remain open.

## Array shape and input reuse

[Proof](../notes/core/when-reshaping-a-matrix-array-cannot-replace-a-second-return.pdf) · [TeX](../notes/core/when-reshaping-a-matrix-array-cannot-replace-a-second-return.tex) ·
[Fixed interface](#spatial-directions-per-issue)

On independent tiles suppose every nonzero tap direction in
each input channel reaches more than two thirds of the outputs.
At two fresh forms per channel on average per tick, an eight-tick
budget per tile forces the delivered forms to be a basis. The
dual basis exposes how often each form must occupy array slots.
Even with free reuse no fixed rectangle at the paired product
budget can finish that fast with one spatial direction per issue.
Two independent blocks match the paired count.

A finite example uses 128 channels on each side and a 512-byte
paired return. The stronger rate bound requires limiting the total
number of forms, even if execution runs longer. This condition
concerns decoded operands. Recombining cached inputs for free
would change the result. The example uses prescribed filters.
The [trained rank test](applications.md#tolerance-at-the-residual-output)
does not establish the response support condition.

## Position-dependent affine programs

[Proof](../notes/core/from-rounded-output-slack-to-a-spatial-issue-bound.pdf) · [TeX](../notes/core/from-rounded-output-slack-to-a-spatial-issue-bound.tex) ·
[Stationary case](#tolerant-filter-rank)

Restrict the inputs to a box where the receiver bounds the
affine error. Two opposite corners charge the absolute row
error across all channels. Erase one common spatial direction.
The largest entry of that direction chooses a pivot position.
An arc joins the pivot input to another position's input at
the same tap. A path from a zero root to a unit perturbation
must spend error somewhere. Summing these costs gives a
test on the reference alone. For n sites, at most r roots per
pivot and d features per channel, a pass forces at least
1 + ceil((n−r)/d) issues.

On a constructed 1024-channel family with one code of slack,
aligned readers need at least nine ordinary issues on one tile.
A paired control takes eight. Redistributing the readers permits
four ordinary issues at the same per-channel spectra. This
changes the width from the earlier example. It does not extend
the trained-filter check to nonstationary programs or establish
a batched service rate.

## Tolerant filter rank

[Proof](../notes/core/when-a-final-code-tolerance-still-forces-filter-rank.pdf) · [TeX](../notes/core/when-a-final-code-tolerance-still-forces-filter-rank.tex) ·
[Exact case](#when-final-codes-identify-a-row) ·
[Trained filter check](applications.md#tolerance-at-the-residual-output)

A replacement may change a filter while keeping each final
clipped and rounded response within e codes. A direction
discarded in each deficient channel can be signed so their
reference effects add at one output. Rounding the joint input
inside a single response slice costs at most one largest
coefficient. The resulting bound applies to real replacements
on an integer input domain.

With one code of slack, two constructed banks have equal
per-channel spectra and per-output absolute sums. Aligning the
affected readers forces full tap rank somewhere. Dispersing
them permits a pointwise replacement. For a common stationary
replacement on T independent tiles the aligned case needs
at least T + ceil(15T/2) ordinary issues versus eight paired
issues per tile. The dispersed case needs at most four ordinary
issues per tile. These are counts in the shared-direction model.
No latency, trained accuracy or unrestricted routing follows.

## Shared port without channel quotas

[Proof](../notes/core/pricing-a-shared-matrix-port-without-channel-quotas.pdf) · [TeX](../notes/core/pricing-a-shared-matrix-port-without-channel-quotas.tex) ·
[Fixed panel](#equal-activation-panels) · [Cold path](applications.md#retiled-spatial-service)

An issue may choose 2C slots from any of C channels without limits
on repetition. Slots still use one channel and one prepared form.
All slots contribute along the same spatial direction. Give a reduced
price to slots in issues dedicated to an end row. Charge the rest
of the capacity once per such issue, irrespective of how many channels
actually occupy it. The resulting bound is uniform over the number
of dedicated issues and their assignments.

If R input channels have rank nine across output filters, N independent
blocks require at least ceil(27NR/C) ordinary issues. With R=C this
exceeds the 26N split count. Counting products alone only forces 50N
slots per channel out of the available 52N. If just one channel has
weights, reading its entire panel takes only 16N ordinary issues
with arbitrary coefficients and C at least 26. The stronger coverage
requirement has a concrete reason.

This proof works over the reals or a field of odd characteristic.
The [binary word proof](#wrapped-words-and-final-codes) uses a channel
quota. Their relaxations are separate.

## Wrapped words and final codes

[Proof](../notes/core/from-final-codes-to-matrix-issues-with-wraparound.pdf) · [TeX](../notes/core/from-final-codes-to-matrix-issues-with-wraparound.tex) ·
[Real test](#when-final-codes-identify-a-row) · [Panel](#equal-activation-panels) ·
[Filter checks](applications.md#retiled-spatial-service)

If the only observable is a rounded code, an alternative program
could use overflow deliberately. Use the three reachable ties of
the residual and an integer kernel basis. An additional input one
unit above the middle numerator excludes a modular alias when the
modulus divided by its gcd with the rounding step is at least that
step. A smaller stride admits a counterexample on the witness set.

To count issues after this identification, use a tap determinant
to probe the response without dividing by the determinant. Retain
enough low bits to separate each pair of target directions. The
ordinary lower bound of ceil(163N/6) survives both modulus 65535
and binary wraparound with at least 16 bits, including 32-bit sums
on the selected banks. The reconstruction must be affine modulo
the word before decoding, with a fixed skip and final rounding.
A change of modulus between stages can break this premise.

## Equal activation panels

[Proof](../notes/core/two-destinations-on-the-same-activation-panel.pdf) · [TeX](../notes/core/two-destinations-on-the-same-activation-panel.tex) ·
[Split construction](#staged-line-programs) · [Service](applications.md#retiled-spatial-service)

Would an ordinary sum suffice if given exactly the same activation
preparation as the split program? Give it any two of the 52 forms
per input channel, arbitrary repetitions, omissions, tap coefficients
and linear recombination across N independent blocks. Require only
the final affine response. Even that relaxation needs at least
ceil(163N/6) issues against 26N for two destinations. One block
requires at least 28 ordinary issues. This comparison permits
cross-group mixtures excluded by the [input test](#input-variations-after-fusion).

First count scalar products by independently varying groups of
inputs. The resulting 49N slots alone do not separate the designs.
Next charge a shared direction when a product must reach an output
space incompatible with its partner. A connected component argument
accounts for repetitions and charges at least another 16N/3 slots.
The proof also gives the transfer conditions for a trained bank.
[Wrapped arithmetic](#wrapped-words-and-final-codes) has a separate
proof. Changing the forms, sharing raw pixels or allowing final
error still requires a separate argument.

## Input variations after fusion

[Proof](../notes/core/pricing-independent-input-variations-at-a-shared-output.pdf) · [TeX](../notes/core/pricing-independent-input-variations-at-a-shared-output.tex) ·
[Final-code test](#when-final-codes-identify-a-row) · [Cold schedule](applications.md#retiled-spatial-service)

Test the effect of independent input variations at the shared output.
Charge each operation only where its input can vary. Count overlaps
before adding costs. A filter of length k can preserve any selected
subspace of dimension at most h in h valid output positions. The
filter is an analytical probe obtained from a full-rank tap bank.

For N independent 6×6 patches, allow arbitrary horizontal mixtures
and error cancellation in a common-direction linear program.
If each issue only sees one of several independent vertical observation
groups of dimension at most four, 27N ordinary issues are necessary.
One group can include redundant forms. No intermediate needs to be
correct on its own. With at most two of six basis coordinates per
issue, matching 26N requires at least ceil(15N/8) mixed issues.

On a four-row strip, each group with response dimension exceeding its
input dimension raises the spatial count. Dimension preservation in
a group of size at most three requires a common linear recurrence.
With one of six scalar basis coordinates per issue, integer byte inputs
and activation peak at least 11, at least 32N issues are necessary
for N adjacent 4×4 outputs. The split construction may use redundant
and mixed forms. The ordinary periodic control also uses mixed forms.
This bound alone cannot attribute a gain to a second return.

## Recycling banks between tile and panel order

[Proof](../notes/core/recycling-two-banks-between-tile-and-panel-orders.pdf) · [TeX](../notes/core/recycling-two-banks-between-tile-and-panel-orders.tex) ·
[Replay](applications.md#retiled-spatial-service)

For even panel and tile counts let L be their product.
Start with L resident records. In each tick read an old record
and write a new one, with two equally sized single-access banks.
Allow swaps of neighboring tiles within each weight panel.
The minimum common depth is L/2 + 1 records. Select the bank
by tile, panel and group parity. Swap pairs to keep read and
write banks distinct. Use the two locations released in one
pair of ticks as spares for the next pair. The two address
tables, control and stage registers have separate costs.

For the 26-issue integer schedule, the weight reload and
two capacity constraints admit even group sizes B from 128
through 146 with the stated allocation. The cold finish for
N independent tiles in whole groups is 26N + 3862 + 52B
ticks. This beats the staged 27N bound only if N > 3862 + 52B.
It requires the specified ports and simultaneous arithmetic.
Only B = 128 has been replayed.

## Staged line programs

[Proof and construction](../notes/core/choosing-the-second-convolution-transform-after-the-first.pdf) · [TeX](../notes/core/choosing-the-second-convolution-transform-after-the-first.tex) ·
[Ordinary control](#ordinary-dense-blocks) · [Deployment decision](program/derivations/spatial-decision.md)

A 4×4 block admits a seven-product vertical transform. Its four
smaller activation forms allow the same transform horizontally.
The three larger forms need two short tiles each. At input peak
8–15 and weight peak at most 14 this gives 52 byte channel dots,
or 26 split issues. The archived contracts admit this choice on
eight of ten ranges. When direct sums fit [−32767,32767], an
odd modulus permits two 16-bit return fields per column.

In a staged ordinary program every scalar return serves one real
or complex vertical mode whose line result must be correct.
At least 30 ordinary issues are necessary for one block. After
arbitrary horizontal batching of B independent blocks at least
27B remain necessary. Overlapping inputs change the bound to
24B + 3r, where r counts components of the overlapping horizontal
input windows. A continuous strip has r = 1. The proof does not
separate all staged programs there. Fully fused ordinary programs
can also bypass the intermediate contract. Their single-block
lower bound is only 23. These are counts, without transform or
memory service.

## Ordinary dense blocks

[Proof](../notes/core/a-single-return-construction-for-dense-spatial-blocks.pdf) · [TeX](../notes/core/a-single-return-construction-for-dense-spatial-blocks.tex) ·
[Contracts](applications.md#cold-residual-finish)

A six-sample line with three taps needs exactly five issues at
two products per channel and one spatial direction per issue.
A common sum reduces each output to a two-product correction.
Combine this with periodic filtering on the other axis. Four
real terms cost twenty issues. The remaining two directions
use twelve more by pairing real and imaginary parts.

For 4×4 outputs, input magnitude D ≤ 15 and weight magnitude
G ≤ 21, the resulting 64 products fit 32 ordinary byte issues.
The paired reference uses four smaller tiles. This tie excludes
a strict issue advantage for that reference on complete blocks
in range. It leaves intact the [isolated bound](#spatial-directions-per-issue).
The construction fails at D = 16. A faster paired mapping or a
limit on reconstruction and buffering could change the decision.

## Mask isolation

[Proof](../notes/core/a-mask-test-before-selecting-a-spatial-return.pdf) · [TeX](../notes/core/a-mask-test-before-selecting-a-spatial-return.tex) ·
[Decision](program/derivations/spatial-decision.md) ·
[Published comparison](../literature/papers/2022-li-sige.md)

For T requested 2×2 tiles let J count those sharing no input
with any other request. Let E equal distinct input sites plus
advancing positions minus 16T. The issue certificate requires
E greater than twice the overhead. Always 9J−8T ≤ E ≤ 2J−T.
Separated diagonal pairs reach the upper edge. Dense squares
approach the lower edge per tile. Unions of full 4×4 outputs
cannot pass even at zero overhead. This excludes a proof,
not the possibility of faster execution.

## When final codes identify a row

[Proof](../notes/core/when-final-rounded-codes-force-the-entire-affine-map.pdf) · [TeX](../notes/core/when-final-rounded-codes-force-the-entire-affine-map.tex) ·
[Cold comparison](applications.md#cold-residual-finish)

On a finite domain the signed active rounding boundaries
identify an affine map precisely when no nonzero affine
change satisfies all inward directions. With a tied skip,
three consecutive ties to even and tangent samples suffice.
The test uses the same input on both paths. A different
tie rule or one-code tolerance permits a counterexample.

For an input channel spanning the tap coefficients, recover
the spatial window map by a right inverse across outputs.
If the requested origins use P distinct input sites and k
origins have both right and lower neighbors, ordinary issues
with q features per channel and one shared direction need
at least k + ceil((P−k)/q) ticks. Mask geometry therefore
enters before choosing a matrix return. Dense regions can
fail this sufficient comparison even at identical precision.

## Dense filtering widths

[Proof](../notes/core/certifying-dense-filtering-widths-from-trained-kernels.pdf) · [TeX](../notes/core/certifying-dense-filtering-widths-from-trained-kernels.tex) ·
[Trained comparison](applications.md#dense-reblocking)

For shared minimal activation transforms, a full tap span
forces rational evaluation directions. A trained filter with
unit gcd of full minors bounds the heights of all possible
points through a left inverse. At weight limit L, rank r
of the legal patch vectors forces at least N−r wider planes
among N. The bound is attainable with unlimited activation
width. It remains necessary under activation limits.

A vanishing polynomial eliminates an entire upward family
of output shapes. Five such checks suffice for all ordinary
minimal rectangles below two issues per output. Additional
products, channel mixing and modular methods change the class.

## Two returns before an exact division

[Proof](../notes/core/exchanging-return-bits-for-memory-before-an-exact-division.pdf) · [TeX](../notes/core/exchanging-return-bits-for-memory-before-an-exact-division.tex) ·
[Full spatial path](applications.md#paired-spatial-service)

Two n-vectors agree in their k low bits. The reader needs each
first value and the exact shifted difference in b-bit residues,
with b at least k. Beyond nb bits per packet allow u and v more
bits. The producer needs exactly max(0, nk−u−v) persistent bits
with all promised inputs and no feedback. Anticipating the
second packet lets the first sender omit common low bits.
For a spatial inverse one signed row range can remove the need
for state on a narrower domain.

## Spatial directions per issue

[Proof](../notes/core/how-many-independent-returns-does-a-convolution-need.pdf) · [TeX](../notes/core/how-many-independent-returns-does-a-convolution-need.tex) ·
[Integer returns](#precision-under-a-constrained-convolution-return)

Fix one shared arbitrary 3×3 filter with C channels and independent
4×4 inputs. An issue supplies 2C products to one fixed spatial
direction, or C each to two. With exact linear filter forms and
linear output combinations, the latter needs eight issues per
patch. One direction needs ten or eleven on an isolated patch.
The construction shares the middle tap of two adjacent outputs.
The obstruction uses the span of coefficient maps after erasing
selected output directions.

Jointly mixing t independent patches still requires at least
t + ceil(15t/2) ordinary issues. Shared pixels change the space.
For a dense 2×4 strip the corresponding bound is fourteen, below
the sixteen issues of two split tiles. This does not certify a
gain for dense inference or for arbitrary modular decoding.

## Precision under a constrained convolution return

[Proof](../notes/core/choosing-integer-convolution-precision-before-inputs-arrive.pdf) · [TeX](../notes/core/choosing-integer-convolution-precision-before-inputs-arrive.tex) ·
[Trained comparison](applications.md#binary-returns-on-trained-spatial-filters)

For independent inputs in the unit box let e be the absolute
error of one weight and t its decoded value. With nearest
activation coding at maximum D, its contribution to the sharp
worst absolute output error is e plus max(|t|−e, 0)/(2D).
The last rounding boundary and the endpoint witness this
choice. Select one D across all outputs and optimize weight
formats within each filter. Only format limits need testing.

On the binary path order the interior, then pairs on row zero,
column zero, row three and column three. Each pair repeats one
parity and finalizes one carry bit. No earlier word needs revision.
Restoring common weight divisors precedes the parity test.

## Binary returns for an integer Winograd inverse

[Proof](../notes/core/the-binary-return-cost-of-an-integer-winograd-inverse.pdf) · [TeX](../notes/core/the-binary-return-cost-of-an-integer-winograd-inverse.tex) ·
[Integer basis](../notes/others/convolution/integer-winograd-reconstruction.pdf) ·
[Odd modulus control](../literature/papers/2020-liu-residue-winograd.md)

In s axes of F(2,3), retain b low bits of every endpoint-factored
product, b at least s. The output modulo 2 to the power b
needs exactly s times 2 to the power s−1 additional joint bits
for unrestricted integer inputs. Each axis contributes a sum
and a difference. Counting their independent high parts in the
inverse image gives the sharp cost.

For a 2 × 2 tile one two-bit field and two parity fields suffice.
With 64 input channels and signed magnitudes through seven,
nine different spatial answers share the same 16-bit product
residues. Independent low prefixes need 15 bits per corner,
17 per edge and 18 per interior product. Four spare corner bits
carry the joint record in sixteen 16-bit words. The matrix must
still expose high parts or signed wraps to the encoder.

A single odd modulus also fits 16 bits and needs a different
reduction. Direct convolution avoids the inverse. Moving the
inverse before the return may avoid these products altogether.
A useful design requires a physical comparison under the same
weights, input range and matrix resources.

## Late sums and exact accumulator width

[Proof](../notes/core/when-late-group-sums-replace-accumulator-bits.pdf) · [TeX](../notes/core/when-late-group-sums-replace-accumulator-bits.tex) ·
[Width objection](applications.md#shared-value-sum-and-signed-partials)

A matrix row is issued before the available grouping of value
sums is known. Each receiver sees its own sums. The worst
over partitions of the within-group absolute deviations from
the median suffices to size one wrapping word. A unit pair
difference in a maximizing partition certifies the exact
information requirement.

Under the stated overlap and integer conditions an ordinary
single row without overflow must instead price deviations
on the common coarsening. Even a nonlinear decoder cannot
avoid that cost. On 128 coordinates a one-position shift
of the split can force 21 instead of 16 bits. The proof
permits arbitrary signed byte recoding on the ordinary path.

Knowing the partition before issue removes the gap.
Transmitting one extra input per column can also align the
two consumers. This is a constructed separation. It requires
real side information and full-width final reconstruction.

## One more observation of the value matrix

[Proof](../notes/core/what-one-shared-value-sum-adds-to-a-matrix-product.pdf) · [TeX](../notes/core/what-one-shared-value-sum-adds-to-a-matrix-product.tex) ·
[Sum-normalized control](#normalized-products-with-bounded-integer-rows) ·
[Projection search](../literature/papers/2008-mckilliam-projected-grid.md)

A probability row of length n supplies signed integer codes.
Only their dot product with an unknown integer value column
is observed. Both integer magnitudes are bounded by H.
For H at least n−1 the best worst-case error over the full
value range is (n−1)/(2(2H+n−1)), even with arbitrary
nonlinear decoding. A peak-scaled row attains the limit.
For any proposed row, two opposite integer columns give
the same dot product on a hard probability input.

Add one column sum shared across queries. A fixed scale
and mean restoration project out common coefficient error.
For n=128 and H=127 the single-product limit is 16.67%.
The projected scheme reaches 12.60% with a sorted search.
Selecting between floors and nearest integers by group
counts and sums alone gives 14.17%. The chosen codes need
16 signed accumulation bits plus a 24-bit correction stage.

Centering and the Euclidean search have direct precedents.
The result distinguishes information available at the decoder.
It assumes a common value panel and independent row decoding.
New reductions, selection and correction are paid operations.
A smaller uniform bound is not a prediction of mean task quality.

## Normalized products with bounded integer rows

[Proof](../notes/core/how-lane-and-accumulator-limits-control-normalized-products.pdf) · [TeX](../notes/core/how-lane-and-accumulator-limits-control-normalized-products.tex) ·
[Fixed types](../literature/papers/2010-reznik-discrete-probability-quantization.md) ·
[Scale composition](#scale-labels-for-normalized-mixtures)

Normalize a row by the sum of its integer codes before observing
the values. Let n be its length, H the highest code and B the
sum limit. If H is at least n−1, the exact worst error as a
fraction of the value range is the larger of two terms.

- The largest j(n−j)/(nB) for positive j up to both B and n/2.
- The largest j(n−j)/(n(H+j)) for positive j up to n/2.

A peak threshold selects a total. A balanced rounding step
constructs the integers. An equal-tail input proves each
lower bound against arbitrary encoders. With smaller H the
note specifies which witnesses remain valid.

For 128 positions and H=127 the best static sum of 159
forces 20.13% error. The variable optimum of 17.25% needs
a sum limit of at least 186 and attains it. Signed values
bounded by 127 then require 16 ordinary accumulator bits.
These are uniform bounds on one operation. Selection, division
and the ability to exploit narrower partial sums require a
separate implementation argument.

## Scale labels for normalized mixtures

[Proof](../notes/core/when-local-precision-survives-global-normalization.pdf) · [TeX](../notes/core/when-local-precision-survives-global-normalization.tex) ·
[Receiver motivation](applications.md#choosing-the-normalization-target)

Each block has a normalized shape and a positive mass.
Approximate both, then divide the combined value sum by the
combined decoded mass. With independent bounded values the
worst error over arbitrary mixtures is witnessed by at most
two block instances. For each ordered type pair, testing the
signed excess on probability prefixes gives an exact upper
limit on their gain ratio.

With known types, fixed shapes per type and local scale labels,
a common mantissa range factor F and J labels work exactly
when the J-th root of F fits the geometric mean of these
limits on every cycle. Shortest path distances set the scale
tables. This permits opposite rounding directions at two
types with the same local error. In the example at the local
limit either type admits three bits separately. Together
they need nine labels, even with arbitrary real table entries.

An unbounded number of copies justifies arbitrary mixtures.
Restricted graphs admit the upper certificate but may avoid
the witnesses. Exponents, table precision and final accumulation
are separate charges.

## When one possible maximum step changes a packet

[Proof](../notes/core/what-one-more-score-level-costs-at-the-matrix-port.pdf) · [TeX](../notes/core/what-one-more-score-level-costs-at-the-matrix-port.tex) ·
[Values already consumed](#when-rounded-attention-must-keep-the-entire-value-prefix)

For a monotone code at the final maximum, traversing a run of
equal codes may be observable only after a later maximum.
If all advances zero through H are possible, the alphabet has
one dead symbol plus the sum of min(run length, H+1) over
positive runs. Arbitrary future values and one probe token
allow even a threshold to distinguish all these cases.

For a 40-coordinate head and 128 keys take the nearest-even
integer to 127 times two raised to minus the gap divided by
eight. The 40 possible final coefficients fit six per 32-bit
word. Even one possible step of uncertainty excludes six
rows per 128-word packet. All 65 live or expired gap states
fit five per word with enough spare bits to carry five maxima.
A signed-byte dot product realizes the converse.

This is a fixed single-message result. Full fusion, later
corrections or direct access to query and key data require
their own accounts. A return code does not supply the maxima,
parallel reductions or decoder throughput for free.

## When rounded attention must keep the entire value prefix

[Proof](../notes/core/what-rounding-before-normalization-keeps-alive.pdf) · [TeX](../notes/core/what-rounding-before-normalization-keeps-alive.tex) ·
[Graph dimensions](applications.md#grouped-rows-in-a-latent-denoiser)

Compute rounded weights relative to the final score maximum.
Use the same integer weights in the numerator and denominator.
A count and value sum for each live score gap suffice. Future
maxima recover a triangular system of responses. Each such
table is a distinct state when the suffix can supply the
separating probes. Two thresholds still suffice under the
proved range and suffix-length conditions.

With fixed public scores, stack the query-gap membership maps
before counting images of the shared value matrix. A seven-axis
dot product can give each of 63 queries its own 64 live tokens.
The last 64 keys and values then distinguish every one of
the 255^(4032 × 40) prefixes even at three receiver levels.
Keeping a resident value copy meets this storage obligation.
The witness models a head dimension, not trained activations.
A separate margin bound applies away from exact decisions.

## Matrix returns under row releases

[Proof and construction](../notes/core/when-one-result-per-issue-delays-a-matrix-product.pdf) · [TeX](../notes/core/when-one-result-per-issue-delays-a-matrix-product.tex) ·
[Static control](../literature/papers/2017-dutta-short-dot.md)

Rows of length K+r arrive at different times for a K-lane
matrix engine. Let H = K/r be integral. With one sum per
issue the best schedule is equivalent to batching at most H
successive rows and paying one extra slot per batch.
This statement allows arbitrary nonlinear input formation
and linear output directions with native weights. Project
away a shorter release window. The common space left across
weight indices has dimension at most H times the number of
dependent directions in the added slots.

Two independently routed sums can attain the suffix work bound.
The largest improvement over the best single-return schedule
is exactly H−1 slots over streams of arbitrary length. With
four inputs released at times 0 through 3, K = 256 and r = 64,
the two completion times are five and seven. With all four
ready both finish in five.

Short-Dot already supplies the static count. At a full batch
the integer data path needs at least K−r widened lanes in
one issue and a cold single-read encoder must distinguish
every possible K-code anchor vector. Differences and one
retained vector attain these requirements. Weight availability,
receiver bandwidth and scale compatibility can still reject
the construction.

## When padded issues reverse the product decision

[Derivation](../notes/core/when-padding-pays-for-an-early-filter-issue.pdf) · [TeX](../notes/core/when-padding-pays-for-an-early-filter-issue.tex) ·
[Scalar baseline](#when-earlier-frames-cannot-buy-earlier-products)

Take two outputs of a three-tap temporal filter, C channels,
two missing planes, q independent possible scales and K products
summed into each matrix result. The ordinary optimum is the
larger of ceil(4C/K) and 1 + ceil(3C/K). The first counts
products. Killing one output direction gives the second.

One issue can precede both the frames and the scale at that
total in exactly two regimes. At three issues require
q(3C−K) ≤ C. At four issues put g = 3C−2K and require both
3g ≤ C and 2qg ≤ C. No second issue can move. A common early
direction alone cannot reduce the late product rank. The
positive cases exploit idle lanes. In the four-issue case
a basis on channel triples attains the result.

The comparison allows arbitrary filter transforms and channel
mixing, one output direction per issue and exact unbounded
arithmetic. Segmenting the reduction changes the machine.
A shorter late part has value only on an exposed path.
[The cache check](applications.md#cache-and-issue-compatibility)
excludes the move on the captured Wan pairs.

## When earlier frames cannot buy earlier products

[Derivation](../notes/core/the-cost-of-moving-filter-products-before-a-frame.pdf) · [TeX](../notes/core/the-cost-of-moving-filter-products-before-a-frame.tex)

For dense valid temporal filtering with two outputs and at least
two missing planes, saving s late products relative to minimum
all-late work costs s plus the ceiling of s divided by a−1
early products per independent scale, where a is the number
of ready planes. The formula requires a ≥ 2 and saves at most
a−1 per channel on average. A tap split attains the bound even
against transforms mixing arbitrary channels.

For rectangular video tiles at minimum total product count,
one missing frame lets every product except one plane's worth
move early when the scale is known. Two missing frames forbid
any move. Temporal overlap forces every basis element to be
geometric in time or supported only on the last plane.

Both statements allow arbitrary filters as operands, unit
stride and exact transforms. They fix one code per source
position across all consumers. Reblocking, finite port width
and matrix issue rounding require separate tests.

## When side data fit the result allocation

[Derivation](../notes/core/packing-answers-before-a-common-reply.pdf) · [TeX](../notes/core/packing-answers-before-a-common-reply.tex) ·
[Logical step](#when-four-bits-cannot-meet-the-lane-budget)

A block with one future reply can store a stream per reply.
When the total length fits the ordinary writes and no selected
bundle exceeds one row, bounded queues absorb alignment.
With a separate unpredictable reply per packet, the same
layout can straddle rows. Cyclic word banks give a second
sufficient design.

The 48-lane implementation trades five early products and
five vector additions for eight prepared forecasts and all
their corrections in exactly five 128-word rows. This uses
a different code from the [42-lane check](applications.md#bf16-memory-step).
The logical five-bit threshold alone does not force a new
activation store. One preloaded late bank still leaves at least
24 missing rows for some reply. The 42-lane code meets that
row bound with selective placement. The five-addition code
needs at least 26. Equal side alphabets can have different
service costs. No measured latency follows.

## When four bits cannot meet the lane budget

[Theorem and construction](../notes/core/a-memory-step-for-integer-corrections.pdf) · [TeX](../notes/core/a-memory-step-for-integer-corrections.tex) ·
[Separate memory minimum](#memory-after-early-products)

For p ≥ 7 shifts and p − 3 native products, let a channels
be ready and L < a available for late integer corrections.
At independent weight directions with scalar combination of
the products, the exact side alphabet per channel is

- infeasible if pL < 3a,
- 21 if pL ≥ 3a but floor(p/3)L < a,
- 15 otherwise.

Joint coding still needs the product of those cardinalities.
A smaller projected alphabet forces three intervals of reply
indices that every channel must visit. A fourth interval and
an integer solve break that obstruction. The proof uses
attainable BF16 values at eight shifts.

For a = 112 and L = 48, even a diagonal multiplier per
product cannot reduce the price for 112 distinct Walsh
columns at 128 outputs. Disjoint coordinate columns admit
15 states with that same freedom. A dense change of basis
can also bypass the restriction at extra matrix cost.
[Independent checks](applications.md#bf16-memory-step) include the
separated control. The five-bit implementation is a logical side record.
Physical storage, access and accuracy relative to floating
point are separate questions.

## Memory after early products

[Proof](../notes/core/the-information-left-after-early-products.pdf) · [TeX](../notes/core/the-information-left-after-early-products.tex) ·
[Streaming consequence](#period-and-deadline-at-a-join)

For p dyadic shifts, subtract the sum of all coarser digits
from each digit. This turns the exact profiles into a binary
cube and its negative, each missing its extreme outer corner.
The proof gives the required scalar domain, which includes
BF16 for p up to seven. With e native early products, 0 < e ≤ p,
the joint side record needs exactly

    (2^(p − e + 1) − 1)^a states for a independent channels.

With no early work the base is 2^(p + 1) − 3. The lower bound
allows arbitrary joint encoding, functions on individual inputs
and linear mixing of the early products across output coordinates.
The key is a direct-sum lemma selecting a whole product of
distinguishable coordinate subspaces. Independent weight vectors
are necessary for the stated reduction. The bound is attained
with full late access. Its side memory excludes the early sums.
For INT4 the price of retaining three native products is one
ternary symbol per channel, attained in the streaming program.

## Period and deadline at a join

[Proof](../notes/core/period-and-latency-at-a-streaming-projection.pdf) · [TeX](../notes/core/period-and-latency-at-a-streaming-projection.tex) ·
[Generic register checks](applications.md#ordered-projection-registers)

In each period a common reply and new activations arrive.
Early work on the next batch competes with the current outputs.
When at most one issue per packet can move, the exact period
is the late deadline plus the minimum preparation covering each
reply sufficiently often. The proof permits different early work
on each packet and an adversarial reply in each period.

For the INT4 split 96 + 224, the tight deadline of N late ticks
per N packets requires a period of 4N. Limiting each packet to
one native result requires 5N. Waiting needs 2N but misses the
deadline. Two native sums fit in one word per output under a
different assignment using a ternary correction. One physical
read therefore suffices at 4N. The note charges the extra live
state and specifies the required weight views. If the late
branch first needs conversion of 224 BF16 values per packet
at 128 per tick, the tight deadline is impossible. The earlier
program check does not validate this changed assignment.

## Two reads for ordered quantizers

[Proof](../notes/core/two-adjacent-reads-for-a-late-quantizer.pdf) · [TeX](../notes/core/two-adjacent-reads-for-a-late-quantizer.tex) ·
[Prior codes](../literature/topics/12-adaptive-execution-control.md)

For the [first issue saved](#the-price-of-a-late-branch),
suppose every possible reply needs c early omissions, and one
issue has k distinct ready lanes. A connected component of n
replies sharing register reads needs at least u = ceil(nc/k)
early products and n + u − 1 reads across the replies. Optimize
over partitions within the available early budget. The bound
is exact for independent digit functions, native registers
and fixed read sets.

Store one product per path vertex. A reply takes one product
or adds two neighbors. A spanning tree per channel chooses
which replies match on that channel. Monotonicity of the digits
makes every issued operand and every remaining difference fit,
even when the scale steps are nonuniform. With k = 96, c = 64
and four replies, three products and five total reads suffice.
A one-read port without an extra cycle needs four products.
[Program checks](applications.md#ordered-projection-registers) attain the count.
An adder, extra read and operand synthesis have to be priced
before selecting an implementation.

## The price of a late branch

[Proof](../notes/core/the-cost-of-a-late-branch-in-a-quantized-projection.pdf) · [TeX](../notes/core/the-cost-of-a-late-branch-in-a-quantized-projection.tex)

At one projection panel let a inputs be ready and b arrive with
the common shift. With K native lanes and a cap L for one reply,
at least b lanes are late. The reply must omit at least
max(0, a + b − KL) early channels from the late program.
Add these omissions over all replies and divide by min(a,K),
rounding up. This is the **exact early issue count** if every
reply has room for b and the independent variation tests hold.

One issue can touch a ready channel repeatedly but can only
supply one scalar function along its native weight vector.
For attainment, use a common linear decoder across shifts.
Choose which shifts to match separately on each channel.
The proof constructs enough compatible choices with coefficients
in 0, ±1. The geometric sizes of the digits bound both operands
and differences for any symmetric signed precision of at least
three bits. No widened matrix inputs are required.

Advance knowledge cannot help at **any** budget if only one
shift is possible or late channels fill all required passes.
Otherwise this equivalence holds precisely when just one issue
can move and one issue has enough distinct ready lanes to
cover all the required omissions. The cost of reaching that
ideal can still be hidden by [mandatory transfers](#a-cold-path-through-the-classifier).

## A cold path through the classifier

[Proof](../notes/core/a-cold-path-from-producer-to-classifier.pdf) · [TeX](../notes/core/a-cold-path-from-producer-to-classifier.tex) ·
[Shape and separate arithmetic test](applications.md#mobile-scale)

The working window follows from the graph. Use one loader,
two weight banks, one matrix port and an explicit conversion
stream. The fixed ordinary order pays for a barrier only when
the prior pass, release delay, conversion lead and next pass
together exceed the duration of the first two incoming fills.
For the cold 960 → 320 → 1280 → 1000 deployment in the note,
the maximum possible saving over that order is

    max(0, producer delay − 61) + max(0, pooling delay − 206) ticks.

With both terms zero, ordinary execution meets the last mandatory
weight bound over all orders. With positive terms the expression
is only a ceiling. Even at delays of 256 ticks each the ceiling
is below 2.6%. Stop the dedicated selector proposal for this
control. The dense W8 traffic, simultaneous ports and delays
are assumptions. The image check does not establish them.

## When ordinary overlap is optimal

[Proof](../notes/core/when-double-buffering-eliminates-scale-speculation.pdf) · [TeX](../notes/core/when-double-buffering-eliminates-scale-speculation.tex)

For two weight banks and independent loading, the final
previously unseen slab still needs every position to issue.
If the second and later loads each hide one panel pass and
the first two cover the early window plus one pass, alternating
ordinary sequential fills meet the lower bound. No prediction
or selective write can improve it. In the [cold example](applications.md#cold-projection)
a 3, 3, 2, 2 slab order across the first two panels eliminates
the nine-tick advantage at 140 early ticks. At 176 ticks
the bound leaves at most 33 ticks unresolved.

## One window for all output panels

[Proof](../notes/core/what-remains-after-all-output-panels.pdf) · [TeX](../notes/core/what-remains-after-all-output-panels.tex) ·
[Control](applications.md#cold-projection) ·
[One panel](#choosing-a-refill-destination)

Start with an empty array of q slabs and q possible conversions.
Each output panel needs q+1 slabs. Loads and issues serialize.
While the early window fits within a first fill, ordinary
preloading is optimal. For E extra ticks up to the number
of ready positions, indexed writes can convert each tick into
one saved late issue. A prefix loader without repeated transfers
saves at most floor(E/q) beyond that initial fill. Its first
lost channel in every early panel gives the lower bound even
under arbitrary panel order. Repetition costs at least a slab.

If (q−1) max(0,E−τ) ≤ E for a slab cost τ, the exact gap is
min(τ, E−floor(E/q)). No factor for the number of panels
appears. The local advantage can therefore be immaterial to
the full projection. A shadow context or overlap changes the
model.

## Choosing a refill destination

[Proof](../notes/core/when-a-weight-refill-needs-an-address.pdf) · [TeX](../notes/core/when-a-weight-refill-needs-an-address.tex) ·
[Conditional design](applications.md#one-active-weight-tile)

For each address compute how many positions must be ready
before the old weight rows disappear in order to meet the
deadline. Divide the smaller of early issue slots and live
packet capacity by this required count, rounding down.
That many independent scale hypotheses can rely on the same
destination. Zero required positions admits every reply.
More required positions than exist excludes the address.

For disjoint slots, local lane conversion and one context change,
the deadline is feasible exactly when these counts cover all
replies. Cycling assignments through the same list of positions
lets one issue serve several possible destinations. If a sector
cannot be replaced selectively, ordinary software may instead
rewrite a longer prefix or store multiple predictions.
An overlapping second context changes the premise.

## One early issue for four scales

[Proof](../notes/core/moving-matrix-issues-before-an-activation-scale.pdf) · [TeX](../notes/core/moving-matrix-issues-before-an-activation-scale.tex) ·
[Transfer](applications.md#mobile-scale)

When one scalar lane reads a single input, four possible
rounded digits are independent functions of that input. Count
their span for every subset of possible replies. For a packet
spanning at least two tiles this gives the exact early budget
for any four late caps. The construction permits reuse of
partial sums. A nonzero weight vector per input is sufficient
even when the panel has far fewer outputs than inputs.

An early K-wide issue saves one late issue for every scale
exactly when the last tile has at most K/4 channels. Then each
first prediction has value one under every reply. Additional
work buys savings at chosen scales. This is a new converse
for local conversions and fixed addresses, independent of
the [spatial rank argument](#one-projection-two-resource-prices).
Free nonlinear mixing across channels or a precomputed scale
changes the calculation.

## One projection, two resource prices

[Proof](../notes/core/speculating-on-the-scale-of-a-matrix-input.pdf) · [TeX](../notes/core/speculating-on-the-scale-of-a-matrix-input.tex) ·
[Independent channels](#fixed-and-adaptive-corrections) ·
[Earlier activation record](../notes/core/two-read-widths-for-one-activation.pdf)

Let groups of channels receive independent late choices.
For a group of d channels with q choices, k prepared spatial
columns leave d − floor((d+k)/q) adaptive terms, clipped at zero.
Allocate capacity by the cheapest marginal reductions.
With a full row rank weight matrix and independent difference
columns on one legal prefix, this is optimal even against arbitrary
cross-group predictions. Assign different predictions to adjacent
channels to balance the number of matches under each reply.

For symmetric dynamic INT4 the last row can force any of four
steps on the same prefix. The earlier 29 profiles per element
remain necessary at the exact matrix output even when groups
merge. Yet one common scale for 64 channels requires 48 adaptive
terms instead of 64 when no patterns are prepared. The balanced
prediction needs more metadata given an early product than
predicting the finest scale throughout. This last comparison
is exact within public fixed per-channel assignments.
These are three different prices on the same finite domain.
The witness needs at least three prefix rows per channel.
A rank reduction may disappear at the matrix instruction width.

## Simultaneous interface widths

[Proof](../notes/core/how-many-bits-must-survive-a-graph-cut.pdf) · [TeX](../notes/core/how-many-bits-must-survive-a-graph-cut.tex) ·
[Closest results](../literature/topics/11-operator-fusion-and-streaming.md)

On independent compact input boxes, assume a fixed Lipschitz
definable graph. Before seeing a query, the sender needs
d log₂(1/ε) + O(1) bits for uniform final error ε. The largest
stacked Jacobian rank over queries at a common input equals d.
The local span test is classical. Global sufficiency follows
by covering representatives of inputs with identical responses.
The proof also forces a finite stack to witness the full dimension.

These leading widths hold simultaneously on every prefix of
a stream and in both directions of a tree, when each message
can depend only on inputs on the sender side. The operation
graph itself may branch and rejoin. A bilinear read of a
matrix violates submodularity of this width by a quadratic gap.
Allowing [an earlier query](#the-price-of-sending-before-pairing)
can remove the obstruction. The constants need not be small.
This is neither a bound on codebook search time nor a price
for a discontinuous [activation code](#fixed-and-adaptive-corrections).

## Final interactions

[Proof](../notes/core/observable-interactions-across-an-accelerator-cut.pdf) · [TeX](../notes/core/observable-interactions-across-an-accelerator-cut.tex) ·
[Communication models](../literature/topics/11-operator-fusion-and-streaming.md)

A result F stays at the site owning x. The other site holds y.
Take the derivative in y of the pair consisting of F and the
gradient in x of a scalar projection of F. A rank r at one smooth
interior point forces at least r log₂(1/ε) minus a constant
bits at uniform error ε. The program can exchange arbitrary
messages. The proof uses an oscillatory integral bound on the
part of the input domain that can share a transcript.

For matrix products the rank recovers the leading total cost.
For a row of attention with independently available weights and
values it gives the exact high-accuracy coefficient in every
two-site placement. A separate binary example requires at least
31 lines in a split layout and one suffices with complete pairs
at the same BF16 receiver. Converting between input layouts can
itself cost 32 lines. Neither the finite example nor the smooth
law establishes a separation for a common producer without
checking actual access and remaining variation.

## How many packets can share a correction?

[Coverage theorem](../notes/core/sharing-a-late-correction-despite-arbitrary-early-guesses.pdf) · [TeX](../notes/core/sharing-a-late-correction-despite-arbitrary-early-guesses.tex) ·
[Saturation decision](applications.md#saturating-projection)

Group packet functions whose difference is constant over legal
continuations. If no interclass difference concentrates too much
at any value relative to the number of early guesses, the sum
of the largest class sizes gives the exact worst-case coverage
at every bias capacity. One common reference is optimal even
against multiple arbitrary predictions and late reassignment.
A single continuation certifies the whole lower curve for
each preparation. For affine responses a rank test suffices.

This result counts shared additions at specified packet outputs.
The [rank curve](#fixed-and-adaptive-corrections) instead permits
linear combinations of multiple corrections per packet.
A failure of either sufficient condition does not imply the
necessity of an indexed table.

## When to prepare a projection

[Schedule proof](../notes/core/when-a-late-bias-frees-matrix-issue-slots.pdf) · [TeX](../notes/core/when-a-late-bias-frees-matrix-issue-slots.tex) ·
[Two trained matrices](applications.md#service-through-the-second-projection)

With a common integer shift and a mutable bias before rounding,
a pending first-panel packet replaces one late matrix issue until
the second projection is waiting for its last activated input.
This gives a finite storage threshold. The proof includes bias
formation and a control charging a separate vector operation.
No input clipping is permitted. A delayed reply can consume
the entire advantage.

## Fixed and adaptive corrections

[Theorem and construction](../notes/core/how-many-corrections-must-wait-for-activation-rounding.pdf) · [TeX](../notes/core/how-many-corrections-must-wait-for-activation-rounding.tex) ·
[Classical rank completion](../literature/papers/2009-ivanyos-matrix-completion.md) ·
[Representatives](../literature/papers/1942-rado-independent-transversal.md) ·
[Bisection](../literature/papers/1987-bui-cubic-bisection.md)

An arbitrary early matrix result can be corrected by distributing
late output vectors. Some spatial distributions must be fixed
before the choice. Others can depend on it. For independent
channel menus, partition the channels. Pay the span of spatial
changes for one part, reduced by the fixed capacity down to zero.
Pay the weight row rank for the rest. The minimum sum is the
exact number of adaptive terms. A reference product is optimal
even against arbitrary early predictions.

The proof finds legal finite corners exposing every needed
rank. The compiler constructs both kinds of factors. Positive
linear prices permit a matroid intersection formulation. A
hard capacity can select an unsupported design, and the decision
is NP-complete even for three-bit fractions and binary carries.
A real-valued factor need not be a binary hardware mask. Its
generation, storage and use must still be charged. Correlated
shifts may remove the corners used by the converse.

## The price of sending before pairing

[Program and proof](../notes/core/what-a-second-exchange-saves-at-fixed-output-owners.pdf) · [TeX](../notes/core/what-a-second-exchange-saves-at-fixed-output-owners.tex) ·
[One-way principle](../literature/papers/2015-roughgarden-streaming-communication.md) ·
[Reused response](applications.md#context-message-order)

At fixed channel inputs and complete outputs by position, a message
chosen before receiving anything must work for all opposite inputs.
Stack the response derivatives at a common sender input over those
queries. Independent score and value variation plus the curvature
of normalization can make every score and centered projected
coordinate visible, even with inactive units at a single input.

After pairing, each site needs only a summary from the other half.
Two ordered messages and two simultaneous exchanges have different
costs. The proof gives three separate coefficients or intervals.
For finite inputs, a chain of legal queries extends measured
separation at large distances to distinguish even adjacent balanced
strings at send time. It does not assert numerical separation of
every adjacent pair under one fixed query.

## Anchors across a projection

[Proof](../notes/core/when-the-projection-already-pays-for-the-update.pdf) · [TeX](../notes/core/when-the-projection-already-pays-for-the-update.tex) ·
[Held-out expansion](applications.md#context-expansion)

At a receiver the remote input can act through a pointwise
projection and through arbitrary updates with a known spatial
basis. Fix one input position per independent basis column
so the corresponding rows determine the update. Each other
position independently forces the logarithm of the number of
distinguishable projected symbols. A rectangle argument adds
both directional counts. The finite proof also gives a separation
condition for approximate answers.

For a common residual and injective cross projections the one
lost position can disappear on rounding to a whole transfer.
The same input exchange then meets the optimum with or without
the global branch. No internal layout changes can reduce this
count at the specified final owners.

## Only the fused answers

[Proof and programs](../notes/core/communication-after-a-global-reduction-is-fused.pdf) · [TeX](../notes/core/communication-after-a-global-reduction-is-fused.tex) ·
[Separate outputs](#choosing-positions-jointly) · [Bit bound](#final-interactions)

At each position a local answer can depend on a projection of
the remote channels and on a common vector of pooled statistics.
The final mixed derivative splits into position blocks and a
correction of rank at most twice the summary width. When the
direct derivative has full column rank, eliminate its pivots.
Only interactions on the two hidden input kernels remain. The
readout decides which of those interactions are visible.

This yields both a lower bound against arbitrary coding and an
equality test for a constructive program. For normalization of
a linear mixture the extra rate is the rank of the cross product
of the hidden images. For exponential pooling it is zero, one
or two additional fields per position according to the residual
score and value directions, under the stated readout condition.
An anchor input resolves a cancellation that defeats a test on
identical tokens. A constant readout is a counterexample to
charging every computed moment.

Here rate means bits divided first by log inverse target error
and then by position count, in that order. No claim follows
about fixed-width execution from this limit alone.

## Choosing positions jointly

[Derivation and algorithm](../notes/core/which-positions-to-aggregate-before-transmission.pdf) · [TeX](../notes/core/which-positions-to-aggregate-before-transmission.tex) ·
[Classical intersection theorem](../literature/papers/2003-schrijver-matroid-intersection.md)

Two sites own values and scores separately. Suppose the first
also needs fixed linear measurements of the scores and the
second needs linear measurements of the values. Account for
both first. The exact leading bit cost of the weighted mean
beyond those reads is the size of a largest common independent
position set minus one. The two independence tests use the
kernels of the read matrices and the value width.

The certificate is constructive. On one side of the minimizing
partition transmit a mass and selected moments or individual
probabilities. On the other side transmit only the remaining
score differences. At equal ranks, moving a read from one half
to the other changes the residual price from half the sequence
length to two. The optimum permits arbitrary interaction.
It assumes separately recoverable linear outputs and a fixed
graph as absolute error tends to zero.

## Placing a common source

[Proof](../notes/core/placing-a-shared-source-before-spatial-pooling.pdf) · [TeX](../notes/core/placing-a-shared-source-before-spatial-pooling.tex) ·
[Trained check](applications.md#shared-source-context)

Use the original coordinates of a token on both sides. A full
local row rank makes score and centered projected-value changes
independent in a neighborhood. Two zero-sum spatial couplings
survive at the complete residual outputs. Curvature of normalization
adds directions that the derivative of an inactive coordinate
alone would miss. The two-output proof allows a different local
decoder on each site.

The same graph admits an eight-field message and a seven-field
reply when each token is complete at production. A finite protocol
quantizes projected summaries and their relative mass. The guarantee
covers an entire bounded operator input, without a claim about
image accuracy, model-prefix reachability or conversion cost.

## Directional product

[Proof](../notes/core/directional-communication-for-a-matrix-product.pdf) · [TeX](../notes/core/directional-communication-for-a-matrix-product.tex) ·
[Prior models](../literature/topics/15-accelerator-memory-and-execution.md)

The owner of a k by d contraction needs its product with n
independent unit-ball columns at another site. Let H be its sent
bits and R its return budget. For maximum column error ε below one,
H/k + R/n is at least d log₂(1/ε), and R is at least
nk log₂(1/ε). Arbitrary deterministic interaction is allowed.
A row-space description followed by unequal precision in the two
complementary spaces attains the leading terms at high accuracy.

For exact products of unrestricted signed INT4 operands of shapes
8 by 512 and 512 by 128 the sum of directional maxima exceeds 28,672
bits. A two-message plan uses 32,768. Without a description the
return requires 262,144 bits. The proof does not price the remote
computation. A fixed replicated operand or an output that collapses
different products can remove the obstruction.

## Taps after reuse

[Proof](../notes/core/when-a-narrow-tap-changes-line-service.pdf) · [TeX](../notes/core/when-a-narrow-tap-changes-line-service.tex) ·
[Port schedule](applications.md#reversible-taps)

After one full write and one full skip read, minimize twice the
record width plus the remaining tap reads times the first field.
The four-lane interface has just two nondominated pairs. Below
two reads use 21 bits out of 61. Above two use 20 out of 62.
They tie at two. A different consumer contract or retained
state between reads can change the set of feasible codes.

## Two read widths

[Proof and construction](../notes/core/two-read-widths-for-one-activation.pdf) · [TeX](../notes/core/two-read-widths-for-one-activation.tex) ·
[Common input](#identity-path-storage)

Group words by the entire tuple of answers required through the
first read. With s further bits for a lossless reader, a class of
m words needs ceil(m / 2^s) first-field labels. The sum must fit.
The same packing argument works from the last read back for
several nested fields. Even matching the two alphabet sizes
does not determine the answer.

For four BF16 words in the specified signed dyadic window the
minimum first field is 20 bits. At that width the minimum
supplement is 42 bits. Independent five-bit decoders fail even
with 44 extra bits. A group rank and offsets give a 41-byte tap
field and an 84-byte supplement for a site of 64 lanes including
one shared exponent in the first field. This is a fixed-format
software construction. Its read widths do not include physical
transaction or decoding costs. A receiver requiring only the
final output can allow different representations.

## Identity path storage

[Proof](../notes/core/what-an-identity-path-keeps-live.pdf) · [TeX](../notes/core/what-an-identity-path-keeps-live.tex) ·
[Full block test](applications.md#taesd-shared-input)

Find a product input family with K site values for which the output
at each site reveals its own word. A quantized main path may give a
constant signal on that family. If changing an unseen axial neighbor
up to distance d can change the packet, delivery must wait.
On an L by L interior, the fast bits plus log2 K times expected extra
visits are at least d(L−d+1) log2 K. For raster first visits the
information deficit recurs across disjoint d-row groups.

Both conditions are necessary for this argument. An immediate
identity needs no delayed store. A later saturation can erase earlier
variation. The lower bound charges only observable distinctions,
regardless of how the paths are fused.

## Adaptive spatial replay

[Proof](../notes/core/paying-for-adaptive-replays-of-spatial-inputs.pdf) · [TeX](../notes/core/paying-for-adaptive-replays-of-spatial-inputs.tex) ·
[One-visit predecessor](#two-ordered-interfaces)

Allow arbitrary adaptive re-reads of an immutable site with no
first-visit tag. Count repeated visits plus auxiliary transfers.
Under the same finite product alphabet, numerical tests, storage
interval and mandatory packets, the optimal worst case remains
Θ(N² / (1 + min(I, J))). I bounds first visits only. Every site
must be visited. A program with just replay or just an auxiliary
store can attain the rate.

Several continuations disclose the earlier words but the code
charges a constant times the expected actual repeated visits.
[Directed paths](../literature/papers/2026-zhang-oriented-flows.md)
with overlapping exclusions require a separate [planar cut](../literature/papers/2023-erickson-planar-cuts.md)
argument. The law gives no useful finite lower count by itself.
[TAESD](applications.md#taesd-residual-output) supplies a feasible
program whose number of repeated visits need not be optimal.

## Distance between scales

[Derivation](../notes/core/the-distance-between-activation-scales.pdf) · [TeX](../notes/core/the-distance-between-activation-scales.tex) ·
[Prediction and limits](applications.md#taesd-residual-output)

Each nonzero nearest digit can split at only one dyadic coarsening.
For a nonnegative p-bit ceiling, distance t from 1 through p
splits up to 2^(p−t) distinct fine digits. The number of allowed
distances alone misses their contribution to the required record.

After the independent TAESD check, keep its unsigned arithmetic
and constrain each site peak to one of two bins. For adjacent
steps the previously verified output tests exclude a single pass
at 68 KiB. For steps a factor of sixteen apart, a 33-byte record
fits. The two-bin deduction is conditional on enforced input
support and was made after seeing the results.

## Two dense filters

[Proof](../notes/core/two-dense-filters-with-different-memory-requirements.pdf) · [TeX](../notes/core/two-dense-filters-with-different-memory-requirements.tex) ·
[Comparison](program/derivations/producer-order-decision.md#what-a-scheduler-needs-from-the-numerical-proof)

Two constructed dense W8 filters have the same dimensions, scalar
dependencies, tap ranks, per-row and per-column histograms, arithmetic
and packet width. Their marginal outputs agree under channel symmetry.
After exact rounding one action remains injective, the other factors
through 16 group sums. At the same fast capacity and row-by-row
interfaces, the first needs quadratic auxiliary traffic and the
second needs none for large enough grids. At width 1024 a 128 KiB
ring budget excludes the first even with arbitrary orders. The
grouped ring fits using 456 of 512 lines.

With a second reader of the discarded residue, the grouped case
requires the same traffic rate as the first. These are mathematical
controls. They give no estimate of the prevalence of this structure
in trained weights.

## Two ordered interfaces

[Proof](../notes/core/when-both-ends-constrain-spatial-order.pdf) · [TeX](../notes/core/when-both-ends-constrain-spatial-order.tex) ·
[Interface decision](program/derivations/producer-order-decision.md#when-delivery-can-limit-the-saving)

Consider an N by N local operation with fixed radius, fast storage
linear in N in the proved capacity interval, one visit and final
packets. Let I and J be permitted leads over the first incomplete row
of the source and destination, respectively. With the numerical tests
in the proof, optimal worst-case auxiliary traffic is
Θ(N² / (1 + min(I, J))). A band program achieves it.

An unfinished window can force retention of many possible responses.
A completed answer held for later delivery may carry far less.
Count fresh exposures at the first sample after arrival and decode
already read sites through the actual deferred packets. Rare legal
inputs can make the latter test work even when every all-early packet
is identical. The constants need not give a useful finite estimate.
A modular sum can accept partial results without ordered packets,
invalidating the destination bound for that different interface.

## Neighboring reductions

[Derivation](../notes/supporting/two-orders-between-residual-normalizers.pdf) · [TeX](../notes/supporting/two-orders-between-residual-normalizers.tex) ·
[Decision](program/derivations/producer-order-decision.md)

For a fixed reference a normalized input can be regenerated by
address when its source is live. A skip can follow the same order.
A reduction with separately folded half-rows admits one statistic
message per half-row. A specified serial accumulator can instead
be served by rereading earlier intermediate results.

Counting these paths [reverses the ordering of two programs](applications.md#two-normalizers).
The reference arithmetic changes between the two comparisons,
never between orders within one comparison. This result gives
no optimality statement about every implementation of a reduction.
The standalone convolution lower bound does not transfer by itself.

## Source order and auxiliary traffic

[Proof](../notes/core/when-source-order-can-replace-memory-traffic.pdf) · [TeX](../notes/core/when-source-order-can-replace-memory-traffic.tex) ·
[Line comparison](applications.md#one-shot-delivery) ·
[Graph decision](program/derivations/producer-order-decision.md)

For a square of side N, let L be the maximum distance in rows the
producer may reach ahead of the first incomplete row. At a fixed
radius r, suppose each earlier site contributes g bits of
[distinguishable information](#unfinished-windows) and admits a
sufficient record of u bits. With bN fast bits, ru < b < 2rg, a
linear-size auxiliary store and bounded message width, optimal
worst-case auxiliary transfers have order N² / (1 + L).

Disjoint bands supply fresh deficits even under a data-dependent
order. A transposed raster inside horizontal bands matches the
growth rate. For W8A4 the same peak with truncation can avoid the
deficit incurred by nearest rounding. That is a causal control with
a changed arithmetic contract. The comparison of orders keeps the
arithmetic fixed. Neither comparison is an execution-time result.

## Fixed histograms in a raster

[Supporting proof](../notes/supporting/which-window-bounds-survive-a-fixed-histogram.pdf) · [TeX](../notes/supporting/which-window-bounds-survive-a-fixed-histogram.tex)

For a prescribed multiset per channel, varying only the order of
balanced early words in a fresh band loses at most C(k − 1) log2(m + 1)
bits for C channels, k symbols and m variable sites. A remote
exchange of individual lanes can still force a late step with
the same completion for both prefixes. On one constructed set of
histograms with the [existing coefficient premise](applications.md#one-shot-delivery),
at least 32,640 raster writes remain necessary.

This deduction tests whether the moments themselves explain the
obstruction. It requires the permitted permutations, a compatible
multiset and a movable late value. It does not show that the
trained upstream network produces them.

## Unfinished windows

[Proof](../notes/core/memory-across-unfinished-convolution-windows.pdf) · [TeX](../notes/core/memory-across-unfinished-convolution-windows.tex) ·
[Coefficient test and program](applications.md#window-replay)

A square stencil of radius r on a rectangle of shorter side D has
a prefix with at least 2rD − 13r² + 5r earlier sites facing holes
in one corner direction, for D ≥ 6r − 3. If K site values can vary
independently, outputs must wait and a legal continuation can
distinguish each corner change, multiply by log2 K for a one-visit
bit bound. A triangular order of corners prevents cancellation.
The prefix can depend on the input. No raw-word residency assumption
or particular convolution implementation enters this result.

For a dyadic window peak, an unseen site can set the scale and
sweep offsets across the rounding plateaus of a trained filter.
This proves separation at the delivered BF16 result. Without an
injective tap or observable readout the calculation may fail.
Fixed replays can remove at most one site's information each.
With adaptive addresses a bound from the residual list of possible
corner values requires a test on the actual continuation.

## Storage and traffic in one program

[Proof](../notes/core/compiling-activation-storage-through-a-late-choice.pdf) · [TeX](../notes/core/compiling-activation-storage-through-a-late-choice.tex) ·
[Execution](applications.md#packed-activation-stream) ·
[Placement decision](program/derivations/activation-record-placement.md)

The output of a matrix branch and a vector branch can identify
a quantized row jointly. Even a change from a leaky rectifier to
ReLU can destroy this property. Start from the required outputs,
then ask which live copies the program can actually read.

With independent packets, a common set of representatives,
different response cells there and all reads after the last write,
fix the final record to the minimum attainable with early knowledge.
Give each packet R−1 mandatory copies for R requests, and each
slot R copies. If the mandatory copies match, offer the last copy
of each packet in producer order. After D rejections exactly
ceil(D/R) cells are necessary at that prefix. One grouping and
assignment attains every such minimum. Free production order can
defer the first live cell. Unequal packet alphabets need a new test.

When each pair of labels distinguishes a common larger set and
the response cells differ everywhere, a second bound prices the link.
With k omissions per request, at least (R−1)k replies on one input
must distinguish that larger set, even under adaptive addressing.
This assumes a packet-local sender and no extra reads. The same
program attains the worst-case bound when its pair alphabets fit.
State at the source changes the available interface.

For two possible scales with m individual labels and q joint pairs
per packet, section 5 proves a sharper statement. If the two
omission sets can be disjoint and cells differ everywhere, late
addresses save k log₂(q/m) bits of retained information over blind
addresses. At those two optima the additional reply information
is exactly the same amount. This holds for packet-local replies
without assuming a common transversal for the two scales. It does
not equate the physical costs of storage and communication.

## When an address can replace advance information

[Late control](../notes/core/when-late-address-control-replaces-early-information.pdf) · [TeX](../notes/core/when-late-address-control-replaces-early-information.tex) ·
[Adaptive read test](applications.md#adaptive-read-test)

For each of R possible requests the final answer identifies a
tuple of independent packet labels. Each request uses the same
alphabet size per packet. Require the requests to have different
input equivalence classes at one common input in every packet.
To achieve the early memory minimum after a late disclosure,
each group of packets must have at least (R−1)/R as many eligible
read slots as packets. This is a local condition on every subset.

At equality in the decision-tree count, changing an unread input
within its response class cannot change the retained record.
That fixes which requests can omit the same input even under
adaptive reads. Conversely, expand and match the packet graph,
split the result into read assignments and encode one sum per
omission index. A fixed program per request suffices. Failure
excludes equality, without fixing the intermediate optimum.

## One schedule for every storage cut

[Activation schedule](../notes/core/from-output-accuracy-to-an-activation-schedule.pdf) · [TeX](../notes/core/from-output-accuracy-to-an-activation-schedule.tex) ·
[Direct check](applications.md#retention-compiler)

Prove that a label suffices for a packet and give equally many
distinguishable raw representatives at the required output. With a
common label count across packets and a separately paid raw copy,
the minimum extra cells at any boundary are the pending packet
count minus the maximum matching to later legal reads. Even
adaptive queries and arbitrary joint encoders need that state.
Assign opportunities in reverse time, with a private opportunity
at birth, to attain all those minima simultaneously.

The same calculation at an exact or tolerated output can select
different hardware. It requires the stated availability of every
read and an appropriate product of test inputs. One two-bit and
one one-bit packet suffice to defeat the simultaneous claim for
unequal widths. A late request that changes the reads needs a
separate test.

## Distortion under limited early memory

[Approximate responses](../notes/core/approximating-a-late-activation-rule.pdf) · [TeX](../notes/core/approximating-a-late-activation-rule.tex) ·
[Packed program](applications.md#response-profile-program)

Ordered integer responses admit an injective label formed by
summing over the possible probes. Count the labels near a common
answer to bound the expected error of any program with limited
early state. An explicit program groups nearby labels before
learning the probe. For a finite [delayed scale](#early-activation-conversion)
family at 65 bytes, the minimum expected squared error is between
4 and 9 for real answers and between 8 and 14 for integer answers.

Units are squared steps of the requested code, summed across
127 entries, averaged uniformly over the product family and
the later probe. The target is a delayed response. A different
task can erase these distinctions. A retained wide edge can
provide the missing information.

## Early activation conversion

[Two scales on one integer dot](../notes/core/two-activation-scales-on-one-integer-dot.pdf) · [TeX](../notes/core/two-activation-scales-on-one-integer-dot.tex) ·
[Current-input controls](applications.md#causal-activation-scales)

Positive local scales can share a single unit on a signed-byte
argument for every symmetric A4 code if their primitive integer
factors fit 18. Choose the first scale locally. Restrict the next
one to the compatible set. Integer expansion preserves the decoded
operand and uses one final scale per output when W8 shares its
scale along the reduction.

This commits the first 128 values to 65 bytes. Reproducing a
[delayed anchor](../literature/papers/2026-kang-token-anchored-activations.md)
exactly can need at least 895 bits even at a peak ratio below
three. The sixteen-candidate late control wins on matrix error.
The early construction changes the numerical map. The same
program can implement it without a new instruction.

## Scale choice across a stream boundary

[Zero activation codes and memory](../notes/core/why-zero-activation-codes-can-still-cost-memory.pdf) · [TeX](../notes/core/why-zero-activation-codes-can-still-cost-memory.tex) ·
[Finite W8 certificates](applications.md#binary-scale-test)

If both candidate codes discard the same early values, those values
cancel from the difference of squared input losses. At a matrix output
their relevance depends on cross inner products of early and late
columns. When late values can place the comparison threshold between
the responses of any two prefixes, the controller must distinguish
all prefixes. This condition includes the finite grid of the suffix.

In a BF16 family with 128 early and 128 late entries, comparing
two scales at the output of a W8 reader requires 768 earlier bits.
The same comparison at the input needs none. A larger tolerance,
a different reader or another pass can change the conclusion.
The result prices a bit of numerical control, independently of
[how an activation is delivered](#reuse-and-the-projection-deadline).

## Activation effects with quantized weights

[Four graph paths and the scale calculation](../notes/core/which-activation-effects-transfer-to-quantized-weights.pdf) · [TeX](../notes/core/which-activation-effects-transfer-to-quantized-weights.tex) ·
[Paired trajectories](applications.md#activation-transfer)

The effect of a weight change can reach later layers before
their own activation conversion. With fixed integer codes and
a live real maximum the change transmitted by one group is an
oblique projection onto its code vector. It can amplify a peak
perturbation by the square root of the group length. Non-expansion
after a matrix requires orthogonality of retained and discarded
directions in that matrix's output metric. Equal discrete scales
and equal codes instead stop this path. A skip can bypass either.

Crossing the two interventions in a complete inference run
separates changes of width from changes of output. Uniform A6
already supplies a failure of the additive prediction. This test
does not identify the internal cause of that failure.

## Reuse and the projection deadline

[When reuse substitutes for an activation codec](../notes/core/when-reuse-substitutes-for-an-activation-codec.pdf) · [TeX](../notes/core/when-reuse-substitutes-for-an-activation-codec.tex) ·
[Feeder verification](applications.md#projection-feeder)

For a repeated scan compare each prefix of line demand with
available service after crediting only avoided reads. Repetition
amplifies the per-pass deficit. Pinning the wrong lines can leave
an earlier deadline unmet. A finite ordered schedule gives both
the delivery instants and the peak live line count.

On the same [stored FP4 operands](#scale-storage-and-access)
the sequential representation saves 79 reads over nine panels.
A compiler preserving seven lines of the wider fixed representation
already meets the sequential deadline. Thus fewer transfers do
not by themselves justify a dedicated decoder. The line budget,
local state, or actual per-slot service must bind independently.

## Scale storage and access

[When four bits can include the scales](../notes/core/when-four-bits-can-include-the-scales.pdf) · [TeX](../notes/core/when-four-bits-can-include-the-scales.tex) ·
[Records and ordered regions](applications.md#e2m1-storage)

A fixed record of four scaled E2M1 blocks needs exactly 533 bits
over all finite scales, counting distinct real answers and
identifying signed zeros. Adjacent exponents reduce the minimum
to 512 bits. A base-15 tree of bounded ranks attains both. A
span of two already permits more results than a single 64-byte
line can distinguish.

A sequence has a different test. Given a fixed predictor and
prefix code, every interval of scale packets must fit within
the slots reachable under the allowed lookahead. Earliest legal
placement proves sufficiency, including at a region boundary.
An index gives another option if the reader can afford extra
line accesses. The [format comparisons](../literature/topics/08-accumulation-and-block-scaling.md#which-redundancy-can-pay-for-a-scale)
separate canonical zeros from changes to the numerical grid.

The [regeneration bound](#early-group-release) identifies where
a storage change would matter. Its BF16 accounting and the
joint FP4 code have different contracts. They cannot be combined
into a chip speedup.

## Early group release

[How early group release changes regeneration](../notes/core/how-early-group-release-changes-regeneration.pdf) · [TeX](../notes/core/how-early-group-release-changes-regeneration.tex) ·
[Two residual pairs](applications.md#residual-regeneration)

Each completed scalar of a dense convolution needs all normalization
groups of its input. Earlier products must survive in some partial
sum. Charging them to distinct targets extends the
[whole-vector placement law](#regeneration-across-residual-blocks)
to arbitrary group order, partial accumulation and scalar storage in
wide layers. A narrow readout can profit from group order. Averaging
over its release times still forces the same leading regeneration
cost for deep chains. For the two-pair example more than 83 percent
of the earlier extra work survives without external storage.

With backing memory, charge incoming reads to disjoint intervals.
A stored partial can pay at two neighboring cuts, a complete
scalar at just one. This bounds writes as well. The argument
requires full direct dots, one target per partial and accounting
for every path that can retain an intermediate value.

## Regeneration across residual blocks

[Checkpoint placement across residual normalizers](../notes/core/checkpoint-placement-across-residual-normalizers.pdf) · [TeX](../notes/core/checkpoint-placement-across-residual-normalizers.tex) ·
[Trace and placement verification](applications.md#residual-regeneration)

A short generator input can bypass an information bound on an
unrestricted operator domain. Reopening its computation costs work.
Under whole-site checkpoints and a full normalization barrier,
a skipped convolution site protects a predecessor only if its
entire consumer neighborhood is also skipped. On a square grid
a corner square loses one unit of side per layer. Convexity
bounds arbitrary mixtures by single-layer placements.

Immediately before a residual addition the earlier block output
can save work along both paths. The most recent activation can
only save its own evaluation. A half-width format for that
activation can save a boundary term in additional convolution work
while forcing an area term in extra source reads. The result
prices the dependencies of a prescribed program. It permits any
within-round order, without permitting a coded state or an early
release of partial groups.

## Replay control

[How many replay plans does a decoder need?](../notes/core/how-many-replay-plans-does-a-decoder-need.pdf) · [TeX](../notes/core/how-many-replay-plans-does-a-decoder-need.tex) ·
[Trained comparison](applications.md#trained-terminal-test)

A full-domain decoder must finish a single pass in some order.
Reserve as many future sites as the number of other taps in a
patch. This lets any pair of different prefixes be tested on a
complete patch in the proof scan, independently of visit order.
Enumerating K adaptive address programs of depth R can expose
at most KR missing sites. The storage bound survives on the rest.
For the [trained projection](#trained-terminal-contrast), a
1024-square input needs at least 19,767,144 bits even at the
specified byte observation without replay. With 2 MiB of total
state and 8192 repeated vectors it needs at least ten programs.

If [one continuation exposes a whole row](#whole-vector-replay),
permuting programs bounds the saving per repeated record by
qG(k+1)/2 bits for G rows of q-bit symbols and k = min(K,G).
Grouping rows into buckets attains the bound with sufficient
storage and divisible stripes. In the 32-group example five
late control bits allow 128-byte replay to beat direct spill on
reserved external traffic. Four do not. This stronger premise
has not been shown for the trained projection.

## Trained terminal contrast

[When the last projection needs the early channels](../notes/core/when-the-last-projection-needs-the-early-channels.pdf) · [TeX](../notes/core/when-the-last-projection-needs-the-early-channels.tex) ·
[Prediction and independent verification](applications.md#trained-terminal-test)

At the first differing site in a group, all earlier taps in its
chosen scan agree. Two continuations change just the group's
normalization. A difference of differences removes the other
groups before rounding. A finite path of background settings
bounds the rounding bins needed for the contrast to survive.
Different groups may choose different corners. Within one group
all pairs need a common scan.

This test lower-bounds the information that must cross a cut
without rereads. It applies to arbitrary early calculations.
The [replay schedule](#whole-vector-replay) requires more than
pairwise witnesses. Neither conclusion asserts that early
activation patterns arise from a trained latent input.

## Whole vector replay

[When normalization forces replay](../notes/core/when-normalization-forces-replay.pdf) · [TeX](../notes/core/when-normalization-forces-replay.tex) ·
[Finite certificate](applications.md#late-group-certificate)

A late mean can expose one of G independent groups at the last
rounded output even when every variance and every early moment
used by normalization is fixed. With P early sites and q independent
bits per group at each site, an arbitrary code without further source
access must retain GPq bits. The proof uses the actual output contract.

With an existing backing copy, one reread supplies a full site.
For m retained bits at least q(G−1)P/2, divisible stripes and
a common traffic budget, the crossover is q(G+1)²/2 charged bits
per reread. Below it a parity layout wins. Above it a separate
compressed write plus selective read wins. A permutation proof
prices nonlinear state, adaptive addresses and arbitrary combinations
of these routes. Separate deadlines require the two-budget test.

This conclusion depends on the late alternatives, independently
variable early data, full-vector read unit and paid metadata.
[Coded caching](../literature/related.md#which-records-are-read-again)
supplies the parity principle. A free preview or recomputation changes
the question. Actual parity bandwidth and timing remain separate.

## Normalization and a projected skip

[What survives a normalized residual join?](../notes/supporting/what-survives-a-normalized-residual-join.pdf) · [TeX](../notes/supporting/what-survives-a-normalized-residual-join.tex) ·
[Graph evidence](applications.md#transfer-to-a-skip-add-residual)

Two graph edges give no automatic right to budget two separate
errors. If only the add matters, vary the input by an offset per
normalization group. The normalized path is unchanged in real
arithmetic. The shortcut responds by the corresponding group sums
of its weight columns. Null directions disappear. Spatial contrasts
of the joined output eliminate all such offsets, even for an
arbitrary nonlinear main branch after normalization.

When residuals remain separated modulo that offset space, the exact
return count sums the covering numbers of the attainable projected
means at each residual. The proof gives a margin test under bounded
rounding. Known residuals, early projection and rereading the source
change which information must actually cross a link.

## Scale selection and the return slot

[Joint choice and return](../notes/core/when-a-range-test-removes-the-scale-field.pdf) · [TeX](../notes/core/when-a-range-test-removes-the-scale-field.tex) ·
[Prior numerical check](applications.md#scale-and-window-check)

A block decision changes the possible answers even with no shared
mode across lanes. First determine the actions allowed by the local
user. The remote code must cover one acceptable answer for each
input after that choice. With a restricted observation the action
must work throughout its observation class. Disjoint witnesses and
an attaining policy give matching bounds including joint encoders.

For two overlapping reductions and a sign, let a block of five
endpoints retain unit absolute error through magnitude t and
allow h = 17/16 thereafter. With real inputs up to 4h and scales
anywhere in [1,h], a 4096-bit slot for 128 lanes admits t up to 2.
Thirty more bits raise the limit to 1+h with a second range test.
Maxima alone cannot use those thirty bits to raise t. With 31
extra bits every threshold in (0,4) fits under unrestricted coding.
Independent groups of four instead need 32 extra bits beyond t = 2.
An explicit return schedule prices storage and the neighboring path.

At t = 2 a scalar map of each endpoint in isolation needs at least
88 distinct responses per position even with unrestricted levels.
Five levels attain that bound. The block maximum permits one
32-bit word per lane including the hidden mode. The comparison
requires two independent quality obligations. It does not exclude
more general vector representations or establish a trained graph
with these obligations. The counts and schedule are analytic.

## Scale metadata at fixed error

[Exact error and scale cost](../notes/core/what-a-scale-costs-at-fixed-output-error.pdf) · [TeX](../notes/core/what-a-scale-costs-at-fixed-output-error.tex) ·
[Scale test](../notes/supporting/when-scaling-attains-the-independent-set-bound.pdf) · [TeX](../notes/supporting/when-scaling-attains-the-independent-set-bound.tex) ·
[Interval certificates](applications.md#scale-and-window-check)

For an independent grid the weighted count of independent column
sets lower-bounds the exact linear response count. A ratio graph
and a unimodularity check test when allowed scales attain it.
The count has [combinatorial precedent](../literature/papers/2017-galashin-postnikov-purity.md).
Optimizing exact coincidences can miss the best approximate code.

If all input differences that can share an answer lie on one line,
count the legal steps on each parallel line and group by permitted
diameter. This gives an exact message minimum against arbitrary
encoders. In two overlapping sums an endpoint perturbation θ admits
one packet already at error θ. Simply using the nominal sums needs
3θ. A mode unknown to the receiver can reverse feasibility. Sharing
the mode across a pair of lanes restores the bound for a specified
two-mode family. A hardware grouping cannot imply scale equality.

## Activation labels and window responses

[Count, sharp extremes and construction](../notes/core/which-activation-test-changes-a-window-packet.pdf) · [TeX](../notes/core/which-activation-test-changes-a-window-packet.tex) ·
[Finite oracle](applications.md#window-label-check) · [Modular comparison](../literature/papers/2009-dickenstein-additive-edge-labelings.md)

Under a stated separation margin the numerical output determines
each integer sum. An odd cycle of pair sums can force every code
to survive even without a dominant coefficient. For neighboring
stride-one sums of any length, an additional label of one endpoint
changes the distinguishable outputs according to gaps in each
label class. Contiguous classes minimize their number. Interleaving
classes by residue maximizes it. This applies before choosing direct
or transformed evaluation.

For a concrete four-level contract, five groups of 128 lanes fit
one 4096-bit packet with a sign flag. A magnitude test of the same
width forces two. The sign construction uses five low nibbles and
two small radix-five indices per word. A literal table realization
costs 128 KiB of replicated tables across both endpoints. A program
permitted to form the same joint code is a valid competitor.

## One test for early and late service

[Exact test and counterexample](../notes/core/a-single-test-for-storage-prefetch-and-response-time.pdf) · [TeX](../notes/core/a-single-test-for-storage-prefetch-and-response-time.tex) ·
[Finite oracle](applications.md#all-dialogues-on-small-interfaces)

Each context requires a common field and one of several independent
private fields. The [attention error contract](#precision-feedback)
can induce these demands. Given a fixed deadline and packet widths
in both directions, a recurrence computes the maximum number of
outstanding bits. The total width less the early transfer must fit
both this capacity and the producer store. No nonlinear early code
or interactive protocol improves this criterion. Sending common
bits first and using a request prefix followed by an answer attains
it. Equal private widths allow a polynomial compiler.

For a row or column broadcast of k values, an orientation bit can
instead save log₂(k) − 1 bits against every request-first strategy.
This comparison assumes a power-of-two k, at least four symbols of
power-of-two cardinality and bit messages. The broadcast direction
must initially be known only at the producer.

## When to request a result

[Threshold and packet bounds](../notes/core/when-an-accelerator-should-ask-before-returning-a-result.pdf) · [TeX](../notes/core/when-an-accelerator-should-ask-before-returning-a-result.tex) ·
[Graph check](applications.md#the-actual-residual-reader) ·
[Communication baseline](../literature/papers/2022-pitassi-deterministic-rectangles.md)

A result returns to a vector unit that already knows its own context.
For coordinate maps with interval level sets, count simultaneous
changes of output. When all change tuples can be witnessed, a one-way
signature is optimal in total bits even against many-round dialogue.

For balanced joint signatures and serialized packet widths, minimize
the sum of the signature counts raised to the reverse-to-forward
width ratio over groups of requests. The logarithm in reverse packet
units, rounded up, lower-bounds every interactive protocol. A request
and response cost at most one more packet and attain the bound when
the group responses align. The reverse packet cannot be wider than
the forward packet in this result. A packet saving can leave total
time unchanged when matrix production dominates.

## Early bits for late arithmetic

[Projection proof and routes](../notes/core/when-a-quantized-branch-needs-a-side-path.pdf) · [TeX](../notes/core/when-a-quantized-branch-needs-a-side-path.tex) ·
[Two unrestricted encoders](../literature/papers/2026-zhang-asymmetric-function-compression.md)

Each late word combines an early code with an independent second
operand. If the second operand requires more than half the label
space for each early code, every pair of local label sets intersects.
A common early message must therefore leave a separately decodable
class on every lane. For balanced power-of-two partitions the exact
test is a flow from the class bits to the spare bits of reachable
banks. Arbitrary joint early codes cannot improve this test.

In the integer example a sum and a high bit require one early bit
per lane. Replacing the high bit by a low bit requires two. For
up to 64 low-bit queries even unrestricted joint late coding cannot
improve the total early width. Delaying the side write until both
operands arrive saves two bits per five low-bit lanes. This tests
a code contract, not the distribution of network outputs or device
speed.

## Reading before overwrite

[Exact converse, compiler and port law](../notes/core/which-reads-can-save-a-discarded-matrix-result.pdf) · [TeX](../notes/core/which-reads-can-save-a-discarded-matrix-result.tex) ·
[Network computation](../literature/papers/2014-appuswamy-linear-computation.md) ·
[State dimension](../literature/papers/2010-forney-shortest-basis.md)

Each independent input fills one finite-field cell. One fixed-address
write occurs at each step. The final linear result must be recoverable.
A nonterminal input direction must lie in the span of the directions
of the operations reading its word before replacement, including the
replacing step. This holds on every adaptive execution, since every
write is bijective in its own input at a fixed history. Linear updates
on that trace suffice for all inputs.

Rank r cells and at most r reads always suffice. If every r of N
columns are independent, m cells and b reads per step suffice exactly
when r(N−m) ≤ b(N−b), for r ≤ m ≤ N and 0 ≤ b ≤ r.
Cyclic placement and an integral assignment attain the bound. A
short-dependency receiver can need fewer reads. A wider cell can pack
an extra symbol and invalidate the converse. No bound on a two-write
[volume inverse](#reassociating-the-receiver) follows from this theorem.

## Reassociating the receiver

[Work bound and construction](../notes/core/when-saving-a-matrix-issue-costs-an-output-slot.pdf) · [TeX](../notes/core/when-saving-a-matrix-issue-costs-an-output-slot.tex) ·
[Activation range and scheduling](applications.md#short-volume-products)

A direct inverse from 64 independent products to eight outputs
requires at least 216 accumulator updates per tile in any fixed
invertible basis. With two lanes and programming time equal to
half the tile count per panel, more than 52 short products per
tile on average exceed the available return service. Two temporary
banks permit a partial reduction with 160 updates and a schedule
attaining the issue bound even when every product is short.
This separates reassociation from changing the order or layout.
It does not establish a minimum for general arithmetic graphs.

## When storage replaces prior knowledge

[Theorem and decision rule](../notes/core/when-one-result-slot-replaces-advance-information.pdf) · [TeX](../notes/core/when-one-result-slot-replaces-advance-information.tex) ·
[Reservation calendar](applications.md#result-slot-control)

If each event path sees successive decisions in order of increasing
signed cost, the controller can accept eligible improvements until
the first one stops helping. It then matches a planner with advance
knowledge. A fixed sequence of equal work transfers from a producer
to a consumer admits a one-scalar controller under unlimited storage.

For each fixed depth of at least two, a constructed family needs
advance information growing linearly in the number of decision pairs
to meet the informed deadline at a balanced public flag count.
A single additional result slot admits a fixed policy meeting that
same deadline. Earlier access to the next flag is also sufficient.
Check the actual reservation, release and flag times before applying
this result. A failed path-order test alone proves no separation.

## Graph sharing and exceptional returns

[Analytical proof](../notes/core/how-a-shared-input-limits-precision-exceptions.pdf) · [TeX](../notes/core/how-a-shared-input-limits-precision-exceptions.tex) ·
[Hardware decision](applications.md#binary32-return-budget)

For two linear branches on a common bounded input, the larger
absolute row sum of their sum and difference bounds the combined
magnitude. With rounding included, this can prove that no two
branches need protection together. Cover the possible requests
with the choices available before the matrix issues.

On the eight central planes of a volume filter, one fixed filter
bank makes every high digit vulnerable on some input. At most one
warning can occur per common-code tile. The exact minimax cost
with zero through three control bits is eight, four, two and one
additional issues, respectively. For any fixed bank under exact integer
reduction or full binary32 addition, retain a plane exactly when
some column has 32 times its absolute sum minus the smallest odd
magnitude above the binary32 consecutive-integer limit. All-even
columns are safe here. Independent input patches can
require all eight together. This statement concerns fixed radix-32
digits, exact raw binary32 returns and protection by channel splitting.
[The trained LTX bank](applications.md#trained-filter-control)
gives zero vulnerable columns under the declared weight encoding.
In that case a static certificate dominates the observer.

## When the compiler absorbs the burst

[Bound and construction](../notes/core/when-resident-panels-replace-a-return-queue.pdf) · [TeX](../notes/core/when-resident-panels-replace-a-return-queue.tex) ·
[Event checks](applications.md#interleaved-returns)

With two resident panels a heavy run can be interrupted. Either
the post-use hold forces another run or too little light work
remains to hide the original burst. These alternatives bound the
queue under every schedule with one load per panel and no idle
time. For 512 tiles the minimum is 72 pending vectors when two
updates can use different sources and 96 when both must use one.
The third weight context permits a single delayed vector with
independent sources. It consumes more storage than the queue it saves.

A return split into disjoint subsets needs no larger queue if
at most one child exceeds the per-issue service limit and all can
use the same resident weights. The additional products keep their
issue cost. This links [layout information](#information-for-the-accumulator)
to the alternative with a fixed basis and delayed service.

## Information for the accumulator

[Theorem and integer construction](../notes/core/what-a-window-code-must-tell-the-accumulator.pdf) · [TeX](../notes/core/what-a-window-code-must-tell-the-accumulator.tex) ·
[Cover certificate](applications.md#layout-choice)

Intersect the equivalence relations on output labels still possible
when a tile layout is chosen. At minimum update work each row may
combine only sites within one resulting block. A row split by a
label change adds at least nine updates in three dimensions, even
allowing a fresh basis of active products in each plane. A fixed
fast common-code layout needs at least 243 updates for some
two-code input, against a minimum of 216.

On the specified three-axis grid, fourteen layouts are necessary
and sufficient for all eight-site partitions at 216 updates and
at most four destinations per arrival. Four bits select a layout.
They exclude the product labels and scales. This is a service
result, without a speed claim over an interleaved spatial schedule.

## A four-destination inverse

[Proof and schedule](../notes/core/a-four-destination-inverse-for-volume-filtering.pdf) · [TeX](../notes/core/a-four-destination-inverse-for-volume-filtering.tex) ·
[Layout and service checks](applications.md#volume-return-path)

The three-axis inverse takes 216 scalar updates per output channel.
Ordinary spatial accumulation can require eight destinations for
a single product. Every fixed invertible accumulator basis needs
at least four at the peak. An integer construction reaches four
without increasing these 216 updates. Its decoder uses 17 additions
and subtractions in ten steps per tile. The same issue rate is
possible with an ordinary queue holding half a plane plus a register
under contiguous panel runs. This prices the hardware alternative.

With the stated ports, seven groups repay staged preparation
against a free direct arithmetic floor at the example geometry.
One weight slot fails to hide its overwrite hold. The claim covers
a specific integer graph and a single numerical scale per operand
group, before the next nonlinear operator.

## Exact filtering at a fixed operand width

[Proof](../notes/core/exact-filtering-at-a-fixed-operand-width.pdf) · [TeX](../notes/core/exact-filtering-at-a-fixed-operand-width.tex) ·
[Digit and geometry checks](applications.md#narrow-filtering)

For an independent integer input box, the operand span bounds the
rank-weighted demand on an affine encoder. In particular a full-range
eight-bit source leaves no room for a fixed sum of two independent
codes in one eight-bit input. For four spatial outputs with a 3 by 3
filter, attaining 16 products on the full symmetric INT8 box requires
at least 10 activation bits and 12 weight bits. Both suffice.

Require each product of any minimum-rank filter to be reconstructed
separately. Even nonlinear digit encoders need exactly 10, 44 and
184 eight-bit products on one, two and three axes respectively.
Direct requires 6, 36 and 216. Joint digit sharing and intermediate
ranks are outside this result. The savings on three axes can vanish
after charging weight programming and vector work.

## Minimal filtering under different window codes

[Response dimension and construction](../notes/core/window-dependent-quantization-and-minimal-filtering.pdf) · [TeX](../notes/core/window-dependent-quantization-and-minimal-filtering.tex) ·
[Arithmetic checks](applications.md#window-code-check)

For two outputs per axis, each input position serves a set of
overlapping windows. Fix the observed scalar maps. Sum the dimensions
of the response vectors at each position. One filter grid achieves
that count. It is optimal for arbitrary filters and linear output
reconstruction when attainable single-position changes span these
responses. Dyadic rounding gives an explicit mask including forced
zeros. With two nearby scales, adjacent equal pairs need 24 products
and diagonal pairs 28 instead of two full grids of 16.

The lower bound concerns products coupling input and filter.
Restricting input width, specializing weights or making another
observation can change the decision.

## Causal storage after a graph branch

[Six bounds and the signal law](../notes/core/causal-storage-and-the-price-of-early-information.pdf) · [TeX](../notes/core/causal-storage-and-the-price-of-early-information.tex) ·
[Independent checks](applications.md#causal-placement)

For exchangeable retirements and a fully switchable argument pool,
six integers describe all safe states per observation. They bound
the number of changes, the records held on the argument side and
their sum. Compute predecessors before intersecting across branches.
The physical construction keeps stationary records at their addresses.

For k records and a late split into k private units, each early
message can cover one demand plus the spare units and late service
in both directions. Independent changes add to that service.
Shared unit changes add nothing. Whole sectors can leave gaps even
if the extremes fit. Known-trace assignments can also fail causally
if a future reader determines which physical address must be free.

## Which activation bytes determine capacity

[Derivation](../notes/core/which-activation-bytes-determine-capacity.pdf) · [TeX](../notes/core/which-activation-bytes-determine-capacity.tex) ·
[Equal-output replay](applications.md#activation-packets)

With a global statistic between projections, every row visits each
panel once per sweep. Let H be the bytes excluding the last produced
and first consumed panels, which are distinct. If each excluded
record fits its corresponding input or sum, fixed no-copy capacity
is H plus all inputs, sums and the pinned reservation. Packing an
excluded panel can reduce the pooled peak while saving zero fixed
capacity. Packing a common record reduces both thresholds equally.
A known copy tail gives an implementable sector count from one
observed prefix length. Always charge the raw fallback.

## Five cuts for a local memory interface

[Proof and construction](../notes/core/five-cuts-for-a-local-memory-interface.pdf) · [TeX](../notes/core/five-cuts-for-a-local-memory-interface.tex)

For arbitrary lifetimes, take two directional copy calendars and
slots that can change once from argument to result after release.
Encode each transferable value by an interval track. Represent
each switchable slot by a reservation of the opposite role.
Physical addresses follow from interval assignment in reverse
order for the shrinking store and forward order for the growing one.

At fixed payload, five minimum cuts either reject the schedule or
return three bounds. They limit the maximum argument extent from
below, the dedicated argument count from above and the number of
configurable slots from below. The third term can decide feasibility
even when the first two agree. Across schedule menus, test only
admission thresholds to choose the smallest common flexible budget.

[Physical enumeration](applications.md#physical-store-assignments)
checks continuing addresses and port competition. This is a fixed
deadline test for a supplied menu. The result does not assume that
arbitrary changes of an occupied role or an unpriced reset are legal.

## Two instants and both copy directions

[Proof and algorithm](../notes/core/two-instants-determine-storage-and-copy-cost.pdf) · [TeX](../notes/core/two-instants-determine-storage-and-copy-cost.tex)

Every intermediate crossing one event can use either of two stores.
Count the private input load at one instant and private sum load at
another, plus all units surviving both. The maximum Q gives the exact
fixed capacity without moves, for any birth and last-read orders.
The nested sets reduce [Hall's condition](../literature/papers/1935-hall-representatives.md)
to pairs of instants. A sweep and two assignment passes recover the
critical pair and placement in O(n log n) for n grouped records.

If individual peaks and the private split fit, let D be the positive
excess of Q over capacity. Moving only at the event, the two minimum
volumes are the positive excesses of D over the flexible budget and
over the number of free slots, respectively. A full handover can
require an exchange register. Earlier movement can remove the reverse
term. [Independent assignments](applications.md#two-instant-check)
test both directions, including overlapping resident groups.

## Weight residency as an alternative

[Derivation](../notes/core/when-a-second-weight-context-replaces-a-bank-change.pdf) · [TeX](../notes/core/when-a-second-weight-context-replaces-a-bank-change.tex)

A resident return changes the earlier cut by releasing some input
rows sooner. In the first interval with at most one return, a split
in expansion suffices. The optimum is at one of the two integer
neighbors of the ratio of a raw plane to one input row. A return
in contraction would require another return to preserve row order.

With free selection inside disjoint resident panel groups, each side
of the dependency contributes an excess over the raw image. A fixed
split pays their sum. Changing empty units pays their maximum.
The [design comparison](applications.md#resident-return) accounts
for the second weight context and distinguishes selection from staging.

## Two cuts of an expansion

[Proof and construction](../notes/core/two-cuts-for-an-expansion-and-contraction.pdf) · [TeX](../notes/core/two-cuts-for-an-expansion-and-contraction.tex)

For an expansion into K panels, a global statistic and an ordered
contraction, at least K−2 panels survive from just before the last
expansion sweep until just after the first contraction sweep. Count
argument storage at the first cut and result storage at the second.
Each missing survivor must have moved. This bounds all panel orders
in the first interval before the next weight change can be afforded.

At zero copy volume, flexible capacity saves the positive part of the
smaller of input and partial widths minus the record width, per row.
The last expansion sweep constructs an empty suffix to reassign.
A cheaper code, free transfer service or more usable payload can
remove the effect. The [worked budget](applications.md#expansion-budget)
prices all three alternatives. This is a fixed-width scheduling rule,
even if the scale itself depends on the activation.

## Permanent slots and live copies

[Derivation](../notes/core/which-live-values-force-a-bank-change.pdf) · [TeX](../notes/core/which-live-values-force-a-bank-change.tex)

When every slot stays busy, each permanent slot follows a path through
lifetimes of the same access role. Starting a value after its birth
costs a copy. A minimum-cost flow per role attains the minimum copies
and switches together. Subtract the total number of disjoint full paths
with no late entries from capacity to obtain the minimum flexibility
without copies. With copies each role can keep its minimum count fixed.

Two traces with identical loads at every step can require one or all
slots to be switchable. One extra ordinary slot can beat both designs.
The flow is conditional on a trace. Holes can be enumerated as idle
assignments. [General no-move feasibility](../literature/papers/1991-kolen-class-scheduling.md)
already contains a hard class scheduling problem.

## Finite service after a reduction

[Finite panel schedules](../notes/core/finite-panel-schedules-after-a-reduction.pdf) derive the
minimum service time for one projected output block. A finite queue
can build a lead during a weight change. For fixed panel labels,
saturating each run and preparing in the order of consumption is exact.
With three panels and no lookahead the reachable row count grows in
discrete jumps with the allowed number of weight changes.

When changes cost time, a single sweep per panel reaches the absolute
floor precisely when all partial sums fit the result store and the
remaining raw records fit alongside them or in vector-readable space.
Place the last raw records in preparation order there. Compression
of those records cannot substitute for missing space for sums.
The [archived projection](applications.md#finite-projection) gives a
constructive fixed partition. The theorem starts after the statistic
is available and does not price the producer.

[TeX](../notes/core/finite-panel-schedules-after-a-reduction.tex)

## One global dependency

A repeated local DAG can contain matrix operations, nonlinearities,
joins and multiple readers. Price one crossing copy per value. A
linear program independent of position count gives the leading
execution time under the stated staging and resource assumptions.
A common threshold yields whole-row plans. Periodic issue realizes
their loads with fixed workspace for each fixed rational instance.

For a uniform projection, three plans suffice. Save all sums, save
inputs plus mandatory sums, or save inputs and repeat required work.
In the constructed pair, varying only the inputs to the global
statistic changes the switchable share needed for the compute floor
from 1/12 to 2/15 to 7/48. Halving the input width removes the need
only in the first case, assuming a legal code with no added stalls.

SANA queries and the first ConvNeXt V2 GRN projection illustrate
different dependencies. Their measured timings do not establish this
threshold. Test the actual working set, physical issue and legal
representations before selecting a device.
[Proof and construction](../notes/core/one-global-dependency-and-many-local-graphs.pdf) · [TeX](../notes/core/one-global-dependency-and-many-local-graphs.tex)

## Overlap and bank choice

Count mandatory early work, contributions that may move past a global
vector statistic, and final work. The fraction of completed contributions
bounds both raw inputs still needed and sums already live. Pricing writes
before the first gated operation and reads after it gives a small linear
program. For fixed representations, each phase admits an interval of
input capacities with no leading transfer stalls, possibly empty.
Intersect those intervals before installing a switchable bank region.

For the specified two-phase example a transfer takes 24 ticks per unit.
Changing 60 of 720 persistent units at one tick each gives a feasible
6,182-tick schedule against a fixed lower bound of 6,346 ticks. Both
designs have four staging units. This is a constructed service model,
with a shared issue stream, resident weights and overlapping DMA.
The result needs a fresh test if the statistic consumes the projection
itself, or if an unpriced route already provides the other role.
[Derivation and finite schedule](../notes/core/bank-choice-with-overlapping-transfers.pdf) · [TeX](../notes/core/bank-choice-with-overlapping-transfers.tex)

## Graph release

A position can wait for a vector statistic of other positions. While
waiting it needs a raw row or its open sums under the specified arithmetic.
With freely ordered one-shot production and aligned stores, minimum
backing cost equals the least weight of positions whose removal brings
the pending width within capacity. The removed positions run first
and still supply their contributions. Partial spills cannot beat this
price. Unaligned capacity admits bounds and an exact zero-traffic test.

For two phases using a global statistic the conflict between stores
persists under arbitrary tiling of rows. With small disjoint groups
or early admissible compression a fixed split can suffice. The graph
layout, deletion problem and interval integrality have established
precedents. The proof gives the two-way cost correspondence for this
interface. Weight switching and elapsed time need a separate model.
[Proof](../notes/core/graph-release-and-the-price-of-retention.pdf) · [TeX](../notes/core/graph-release-and-the-price-of-retention.tex)

## Switchable storage

A cut before the final panel charges a position for either its earlier
inputs or its live sums. Opposite requirements in two consecutive phases
give a lower bound against all legal schedules on every fixed split.
For a four-to-two projection followed by a two-to-three projection,
the proof gives matching schedules in two regimes. At equal read and
write prices, with T positions and 2T slots, switching up to T/3 slots
saves no service when an extra weight program costs at least a full
plane round trip. Free programming already benefits from the first
six-slot increment on the stated grid and saturates at T/2. Compare the
saving with the actual change cost.

The result assumes complete incoming planes, a hard phase boundary,
typed storage and blocking issue. Subtiling, free cross-role access
or overlap can invalidate the comparison.
[Proof](../notes/core/how-much-local-memory-must-change-role.pdf) · [TeX](../notes/core/how-much-local-memory-must-change-role.tex)

## Separate store prices

At equal total storage the [joint law](#operand-residency) gives 16 and 17
weight programs for two allocations with the same prefix cost. The first
completed output distinguishes them. Adding the same accumulator capacity
saves one or three programs depending on input storage. This rules out a
pooled capacity summary and independent additive prices for separate stores.
A scheduler retaining store types and order can represent both cases.
[Proof](../notes/supporting/memory-split-and-weight-programs.pdf) · [TeX](../notes/supporting/memory-split-and-weight-programs.tex)

## Gate-dependent choice

[Ratio proof and stability](../notes/supporting/when-a-gate-changes-the-precision-choice.pdf) · [TeX](../notes/supporting/when-a-gate-changes-the-precision-choice.tex) · [Frozen control](https://github.com/Vokerlee/tensor-inference-experiments/blob/ce89e554e6d36a0a2da1a09ff578939ca7d9708e/reports/statistics/2026-12-23-protected-gate/README.md)

For positive residual error profiles, reciprocal columns witness the
worst relative loss over arbitrary nonnegative gains. The comparison
is a [known multiplicative indicator](../literature/papers/2003-zitzler-epsilon-indicator.md).
The profiles and reachable gains determine which choices need to
remain possible at disclosure. A dominant output can make a single
choice sufficient throughout a region of gate magnitudes.

On four SANA calls a single coordinate gives the exact affine minimax
choice, always the same within each block. Only one call passes the
predeclared rounded-error test against both fixed controls. Reject
this selector for that objective. The bound and the observation about
gate stability still hold within their domains.

## Precision by producer order

[Proof and construction](../notes/core/precision-by-producer-order.pdf) · [TeX](../notes/core/precision-by-producer-order.tex)

For an affine receiver with independent bounded input errors, test all
coordinates to identify which groups can meet the target if protected.
Coordinatewise monotone operations admit an endpoint test. Restoring
one group can still increase the error of an individual sample.

When repeated sweeps can be permuted and the projection consumes in
its original order, putting a single larger group last need not cost
any general memory transfers. The full set must still fit. In the
saturated regime an early message must leave at least one safe group
available for the end. The minimum message count follows from the
number of group identities needed to cover all receiver cases and
the number of remaining producer slots. A recoding strategy prices
the alternative of waiting. The SANA geometry illustrates costs,
without asserting the existence of the hypothetical late gate.

## Staged operands

[Replacement theorem](../notes/supporting/when-staged-reads-match-a-direct-route.pdf) · [TeX](../notes/supporting/when-staged-reads-match-a-direct-route.tex) · [Verification](https://github.com/Vokerlee/tensor-inference-experiments/blob/c9fe3712c6a2fa6867ffbc0007250ebc4c56ff70/reports/statistics/2026-12-23-staged-operands/README.md)

When two earlier reads are available, each known result-store request
can use the slot two requests before it. With two independent argument
banks, the staged write avoids the bank needed for the simultaneous read.
Four addresses suffice. This preserves deadlines and adds a local write
and read for each copied line. Late data and a saturated single bank
can prevent the substitution.

The ownership replay checked both bank colors of 612 SANA streams and
174,762 short stream/color combinations. A separate enumerator matched
the [joint formula](#operand-residency) on 367 small budgets. The
verification covers the line interface. It gives no measured timing
advantage to a direct path or to staging.

## Operand residency

[Joint bound and SANA placement](../notes/core/choosing-which-operand-to-retain.pdf) · [TeX](../notes/core/choosing-which-operand-to-retain.tex)

For streamed inputs with one active weight context, the rows that
have released inputs and the output blocks missing rows together
force repeated programs. A further term prices the first completions
when the sum store cannot hold one full column beside the live rows.
The proof gives a schedule attaining the minimum.

For repeated full sweeps a different optimum deliberately writes some
activations to backing. Keeping the original source through all but
the last sweep avoids displacing data read repeatedly. On the archived
SANA geometry a proposed operand route uses 22,436 general memory
lines for source and intermediate data. Allowing interleaving gives
a lower bound of 25,226 lines without that route under one program
per expansion weight. The comparison leaves only a small guaranteed
margin for servicing the additional result-store accesses. It does
not establish a time or quality advantage.

## Opening shared projections

[Derivation and counterexample](../notes/core/memory-while-opening-shared-projections.pdf) · [TeX](../notes/core/memory-while-opening-shared-projections.tex)

A weighted cover prices the inputs or partial sums needed across each
cut. Consistency between covers has a [graph-theoretic precedent](../literature/papers/2017-razgon-matching-width.md).
A one-pass stream can require nearly twice the largest minimum
because old inputs and new sums must briefly coexist.

For outputs sharing all inputs, none of those inputs can be freed
until the last output starts. A linear scan over switch points
and a terminal alternative gives the exact peak. A declining
producer footprint gives a tight external byte bound at aligned
budgets. The numerical example uses identical codes in two storage
widths. It tests a capacity decision under an assumed release profile.
The graph must justify that profile and the physical device must
support pooled storage.

## Matrix panel traffic

[Proof and constructive schedules](../notes/core/weight-programming-and-accumulator-spills.pdf) · [TeX](../notes/core/weight-programming-and-accumulator-spills.tex)

One cold weight slot serves T independent output rows, each using the
same M blocks. The q local slots include the executing sum. For T a
multiple of q, each weight change can avoid q spill pairs. If every
row must visit the blocks in order, only ascending changes count.
Both lower bounds are attained for every programming budget. The note
also handles incomplete groups in fixed order.

With serialized service and T greater than q, permitting reordering
changes the preferred endpoint exactly between q(M−1)/M and q units
of spill-pair cost per weight program, apart from ties. Weights win
above this interval and local sums below it. The [archived panel](program/SERVICE.md#archived-control-and-design-implication)
is outside this interval at equal byte prices. Other producer orders,
extra programmed contexts and overlapping service require a new check.

## Projection service

[Exact schedule and compiler control](../notes/supporting/when-a-second-projection-pays.pdf) · [TeX](../notes/supporting/when-a-second-projection-pays.tex)

Two ordinary projections can produce exactly the same coarse sum and
correction as a simultaneous update. With three local slots, one shared
port, equal transfer times s and n independent updates of length c,
the minimum returned completion is the larger of 2ns and 2s + nc.
A deadline therefore bounds even a compiler that returns only a subset.

In the 40 KiB record example, retaining three K panels locally exposes
an arithmetic benefit that is hidden at one or two panels. A padded
record can remove it. Only the return stage is priced. Both competitors
must be allowed the same retention, earlier selection and omission of
irrelevant work before drawing a graph-level conclusion.

## Spatial admission

[Derivation and controls](../notes/supporting/spatial-admission-before-scale-selection.pdf) · [TeX](../notes/supporting/spatial-admission-before-scale-selection.tex)

For a row-wide two-step scale, a threshold crossing certifies the
coarse choice for all convolution windows containing it. The unresolved
rows determine how many batches need a second record. A compiler can
also price each record from the column sums of absolute weights.

The [SDXL schedule](https://github.com/Vokerlee/tensor-inference-experiments/blob/e2837e39a86b239eade8d4021a7a1c86c316a339/reports/statistics/2026-12-20-sdxl-groupnorm-prefix-window/README.md)
supplies a concrete producer cut with 1152 KiB for parked results.
At an illustrative weight bound of 32,768 and sixteen batches,
ordinary sums fit through nine undecided batches and the proposed
layout through twelve. Three constructed arrangements with the same
histogram cross both boundaries. This predicts storage admission only.
The archived model used BF16 and supplies no measured integer occupancy.

## Late activation scale

[Algorithm and proofs](../notes/core/shared-preprocessing-and-late-scales.pdf) · [TeX](../notes/core/shared-preprocessing-and-late-scales.tex)

A vector reduction selects one of two adjacent dyadic steps. The matrix
unit can project whole panels under alternating choices, retain ternary
differences and correct the mismatches exactly. For one row of 256-entry
panels with a single 32-bit weight-dependent word per output, saving one
worst-case late read costs two early slots and one additional total read.
The proof permits adaptive addresses and arbitrary encoding.

A second path accumulates signed weight corrections while the weights
are present. For 1,280 pending coordinates, retaining the coarse sum
and correction takes 44 bits per output against 51 for two ordinary
range-sized sums. The exact minimum is 42 at disclosure for one
independently encoded output with free activation information. These
are analytic limits. Concurrent updates and real scheduling remain
the application test.

## Arithmetic recovery

[Proof and constructions](../notes/core/reconstruction-with-full-operand-access.pdf) · [TeX](../notes/core/reconstruction-with-full-operand-access.tex)

Allow all operand reads and free affine work, with exact real outputs and
two independently varying operands. At a smooth point, a projection
removes the direct second derivatives of the stored scalars. The rank
of the remaining mixed coefficients bounds the number of charged
products and smooth unary operations, even for nonlinear preprocessing.

For a shared variable filter, keep s scalars and require all output
positions again. Select the remaining positions to minimize the union
of their input windows. Its size times the number of input channels
is the exact cost. Interpolation attains it for irregular sets too.
For a 2 by 2 output tile and a 3 by 3 filter, the optimum per channel
is 16, 15, 12, 9 or 0 as the retained count runs from zero to four.
With disjoint input footprints, concentrating records on complete
tiles can outperform spreading them equally.

If a later request selects one independent matrix row, partial products
from different rows can instead share a scalar. The storage requirement
is the sum of the product deficits divided by the common row length,
rounded up. A linear table of completed answers can require more slots.

These are recovery costs. Fixed trained weights, limited precision,
linear transforms, preparation and port timing need separate treatment.
The [read bound](#limited-reconstruction) and the [conditioning audit](#shared-conditioning)
address different restrictions. For the arithmetic baselines see
[Winograd](../literature/papers/1980-winograd-arithmetic-complexity.md) and
[Lavin and Gray](../literature/papers/2016-lavin-fast-convolution.md).

## Limited reconstruction

[Proof and construction](../notes/core/storage-under-limited-reconstruction.pdf) · [TeX](../notes/core/storage-under-limited-reconstruction.tex)

Suppose a late input selects r of n independent activation signs. A
nondecreasing convex scalar operation follows their scaled sum. Let t
be the most signs that can be omitted while the resulting output
interval still fits twice the tolerance. Put k = r − t. A family of
supports with pairwise intersections below k yields a forced identity
matrix after thresholding the answers. Its rank bounds every retained
representation with limited adaptive reads, using the
[decision-tree method](../literature/papers/2001-radhakrishnan-membership.md).

With every support possible, allow $a$ raw sign reads and $b$ retained
word reads. Additional storage has order $n^{(k-a)/b}$ when $a<k$,
$b$ is a positive divisor of $k-a$ and the fixed word holds the partial sum.
Storing sums attains the order. For one retained read and no raw reads,
limiting the choice to any one of several disjoint regions of width w
gives order $nw^{k-1}$ for $k>0$ and words large enough for a k-term sum.
The support family must still be unknown when the record is built.

These are restricted analytical results. The [conditioning audit](#shared-conditioning)
motivates the recovery question but does not supply these independent
signs. Real widths, usable ports and numerical distinctions must be
established at the cut. Unrestricted arithmetic with full source access
can regenerate the result without extra state.

## Shared conditioning

[Source bound and graph audit](../notes/supporting/shared-source-of-attention-refinements.pdf) · [TeX](../notes/supporting/shared-source-of-attention-refinements.tex)

With fixed weights and deterministic text conditioning, all refinements
derived solely from the caption have at most as many joint states as
their source. In the archived LTX-Video text pipeline one 128-position
branch needs at most 2,048 bits for identifiers and masks. Even a single
4,096-channel value row cannot vary freely in all bits of a binary plane.
This excludes the independent-row premise of the [prefetch bound](#feedback-and-prefetch)
on this input family. It does not exclude useful precision feedback.

LTX and SANA project one caption into many per-block keys and values.
If weights and replay time permit, a reader can regenerate them from
that caption. With unchanged prompts, LTX can also reuse the projections
across calls. In the archived guided LTX shapes the BF16 caption occupies
2 MiB versus 96 MiB for all value tables. Dense value projections span
about 18% to 0.10% of denoiser MACs across the video geometries. These
are analytic costs. No arithmetic saving establishes exposed latency,
and an error limit on the final image need not force individual bits.

## Feedback and prefetch

[Allocation theorem and construction](../notes/core/precision-feedback-under-compiler-placement.pdf) · [TeX](../notes/core/precision-feedback-under-compiler-placement.tex)

Start from a physical separation with independent refinement packets on
one side and a reader input and final output on the other. The output
must determine the demanded packets given the reader input. A kernel
test gives sufficient conditions for realizing these combinations from
one linear producer. Conversely a locally recoverable query can remove
the need for a request if its computation fits.

For every forward symbol grant all reader inputs that could already
influence it. Conditional information in the resulting common histories
turns any legal coded schedule into a fractional allocation of packet
bits. A weighted inequality certifies infeasibility even after fusion,
recomputation or moving a matrix product. An integral allocation is
constructive on one ideal interface when both sides know the history.

If any k of n equal packets can be required and p bits fit before
disclosure, prefetching p/n bits from every packet is optimal when
aligned. With a full-rate transfer time T and disclosure at t within
it, the ideal remaining transfer takes (k/n)(T − t). Independent work
can hide the saving. This extends the [serial rule](#precision-feedback)
to a separate return path. Fixed initial views, all routes, adequate
retention and the actual final quality contract must be checked before
applying it to hardware.

## Precision feedback

[Theorem and construction](../notes/core/feedback-and-activation-precision.pdf) · [TeX](../notes/core/feedback-and-activation-precision.tex)

For a fixed graph, suppose any acceptable final output identifies the
same packets that suffice to evaluate it, given the reader input. A
static sender must cover their union across inputs when the packets
vary freely. A receiver can instead request a set containing the actual
demand. On one serial link the optimal cover weights each set by the
reverse alphabet size raised to its forward cost in slots. The rounded
logarithm of the minimum total weight gives the worst service time for
wide packets. Even interleaved coded exchanges obey this bound. The proof
extracts a single sender input on which every demand is covered.

This extends the [fixed descriptor](program/ARCHITECTURE.md#minimum-early-descriptor-for-a-family-of-width-assignments)
to variable requests, charged replies and arbitrary interaction. A
common support condition quantifies the required packet width. The
[numerical example](../notes/core/feedback-and-activation-precision.pdf)
uses dense softmax rows and one refinement bit per value. The worst
demand changes with simultaneous query coverage even when individual
rows are equally concentrated.

The service saving transfers to final time only under a mandatory serial
phase or additional scheduling bounds. A producer with the scores, a
later operator that removes the required distinction or a placement
that avoids the link can invalidate the comparison. No measured model
or device gain follows from the construction.

## Final completion

[Proof and examples](../notes/core/end-to-end-value-of-early-results.pdf) · [TeX](../notes/core/end-to-end-value-of-early-results.tex)

Fix the final output contract. Suppose each plan finishes at the latest
of its release times plus the corresponding downstream path lengths.
Allow both compilers to choose a plan per graph. When the path lengths
obey exactly a system of difference bounds, each proposed plan has one
test workload that aligns its effective paths. If no single old plan
matches it there, the new device wins on that workload. Otherwise the
matching old plan covers it on every workload. This extends the
[fixed-order comparison](program/SERVICE.md#replacing-a-timed-region-under-bounded-release-skew).

The maximum error from relaxing the graph family is bounded by the
largest distance to a realizable workload, measured by the spread of
path-length errors. The bound is sharp across unrestricted menus.
For one ordered packet port, free slots after each prerequisite and
the mandatory restoration work give exact effective releases.

In the [SANA ledger](#recomputable-data) a downstream reader seeing only
the first row and final producer time, with unchanged opportunities to
shift later, limits the saving to 4,608 model ticks. A reader gated by
producer completion alone saves zero. Actual projection timing requires
its dependencies and shared resource calendar. A change in that calendar
can change the answer even with identical first and last times.

## Recomputable data

[Schedule comparison and proof](../notes/supporting/service-value-of-recomputable-data.pdf) · [TeX](../notes/supporting/service-value-of-recomputable-data.tex)

The SANA-Sprint residual has a resident channel multiplier. Static
last-read reuse is legal in the archived join. Source overlap also
survives the stripe boundary, so retaining the expanded halo cannot
be justified by loss of the input. If some source sites really are
missing, an ordered separation test gives a conditional information
bound for the residual after the nonlinear stencil.

For a first-output deadline $D$, compare the previous best completion
with the best completion on the changed device restricted to previously
feasible plans. Compare that again with the unrestricted new optimum.
The second difference measures the gain from newly feasible schedules.
If the first output advances by at most $h$ ticks, this gain requires
a plan whose old first time lies in $(D,D+h]$.

With two result banks, adding a second argument bank can save 32,740
or 31,851 model ticks in two windows each 1,536 ticks wide. Over the
old feasible menu the saving is at most 4,608. At a first-row deadline
of 2,123,072 or later the modeled full-plane control wins on both
devices. The next consumer supplies no required deadline in this ledger.
These schedule comparisons do not predict device time.

## Shared matrix producer

[Observation threshold, optimal error and finite construction](../notes/core/shared-producer-and-branch-information.pdf) · [TeX](../notes/core/shared-producer-and-branch-information.tex)

An encoder sees $Wz$ on a Euclidean unit ball. A sign from $a^\top z$
selects a function of $Wz$, with $\|a\|_2=1$ and exact ties excluded.
If $a$ lies in the span of the visible rows, a local linear combination
recovers the score. Otherwise the least worst-case message count cannot
improve until extra linear observations can complete that span. Even an
adaptive policy with a smaller budget sees an identical transcript on
opposite sides of an interior tie at every ambiguous activation.
This statement concerns arbitrary encoding and one fixed-length link.

For final rows $c_i^\top z+\sigma d_i^\top z$ with both terms locally
available before applying the sign, the exact error floor without it
is $\max_i D_i$ when the sign is unresolved, with
$D_i=\|(I-aa^\top)d_i\|_2$. Taking the magnitude of the signed operand,
subtracting $D_i$, clipping below at zero and using the fixed sign of
$a^\top d_i$ attains this bound. The [finite code calculation](#finite-activation-codes)
applies to the rows projected onto the tie plane. The proof also gives
a finite grid where incomplete coordinate reads fail under a stated
budget. A source sign and a local reduction are priced separately.

The scalar rule assumes its operands are available. Reading extra rows,
forming dense combinations and broadcasting a result require service.
Quantized observations, a discrete input set, margins or feedback can
change the indistinguishability argument.

## Finite activation codes

[Joint precision bound and construction](../notes/core/finite-activation-codes-at-branch-boundaries.pdf) · [TeX](../notes/core/finite-activation-codes-at-branch-boundaries.tex)

An encoder sees a payload on a Euclidean ball. Every route is possible
for every payload. The decoder sees a finite message and a group of
possible routes. For linear final maps and a common absolute tolerance
per coordinate, let $D$ be the smallest error with the full payload but
without the missing route information. On a unit ball this is half
the largest distance between corresponding rows inside a group.

For $D>0$, find each direction where a pair reaches this distance.
Project the corresponding row midpoints onto the tangent plane and
take the maximum rank $r$ across directions, stacking all pairs active
at the same direction. If $r>0$, the minimum fixed-length record at
error $D(1+\delta)$ costs $(r/2)\log_2(1/\delta)+O(1)$ bits as
$\delta$ decreases to zero. A volume argument covers arbitrary encoders.
Quantizing radial depth and the relevant tangent coordinates attains
that order. The proof treats zero rank and zero floor separately.

Broadcasting one signed component and applying a common sign to
separate components give equal individual row tests, yet the leading
bit coefficients are $n/2$ and $1/2$ for $n$ outputs. A finite input
grid also separates paid route delivery from every payload-only code
at an explicit budget. A branch returning an absolute value can omit
the signal on the same score interval. The asymptotic law assumes fixed
matrices. Applying the finite test requires reachable joint inputs and
a charged selector. Neither result assigns a workload tolerance.

## Score observations

[Placement proof](../notes/core/score-observations-and-placement.pdf) · [TeX](../notes/core/score-observations-and-placement.tex) · [Single-user caching comparison](../literature/papers/2016-wang-sequential-coding.md)

For a fixed set of independent candidate blocks, the receiver term below
also follows from the static caching region. Finite sender storage adds
a joint capacity test. The next question is which candidate sets can be
produced by the graph.

For $q$ scores varying near a tie independently of the payload, some
path of an adaptive tree of scalar observations leaves at least $q-h$
possible winners, where $h$ is the rank of the affine observations on
that path. Finite-valued quantizers are allowed. A perturbation invisible
to all those rows would otherwise produce a new winner on the same path.

Write $k(t)=\max(t(m-\ell),tm-r)$ for the placement cost below.
If an observation costs at least $c$ early slots and a pair comparison
costs exactly $c$, the least early budget is
$1+\min_{1\le t\le q,\ k(t)\le d}(c(q-t)+k(t))$ for receiver capacity
$d$. A comparison eliminates one candidate. Perform it when needed to
fit storage or when the transfer saving exceeds its cost. Under the
eight-route contract the minimum rises from seven to fifteen slots.
The bound assumes exact block recovery, a reserved late selector
and shared early service. A score margin, prior reductions, correlated
outputs or a tolerance on a later tensor require a different test.

## Routing and retention

[Joint capacity proof](../notes/core/routing-and-retained-activations.pdf) · [TeX](../notes/core/routing-and-retained-activations.tex)

At a known handoff, the same receiver record must support the early
interface, the sender's remaining state and every possible late message.
For exact linear records, intersect its row space with each required
output space. If the requirements share a coordinate basis, selecting
coordinates suffices even against dense linear codes.

For $t$ independent candidate blocks of $m$ symbols each, an independent
early scalar and one late request, the minimum useful receiver record is
$\max(t(m-\ell),tm-r)$, given sender storage $r$ and late transfer
$0\le\ell<m$. It must fit both receiver storage and the early transfer
after reserving the scalar. This also covers arbitrary deterministic
coding of full finite products with exact answers. The proof constructs
a placement and optimizes how many binary route questions to ask when
they compete with early transfers. Eight routes can force exactly two
questions even with variable-depth policies.

For linear records on the unit ball with the early answer exact, the
same block test holds below worst-case Euclidean error $1/\sqrt{t}$
at a leaf. Equality can permit a smaller dense record. These are service
and approximation conditions. A graph must supply the route questions,
independent inputs and residual budgets before this predicts a schedule.

## Collective error

[Partial reads and future responses](../notes/core/collective-error-and-unread-inputs.pdf) · [TeX](../notes/core/collective-error-and-unread-inputs.tex)

An early scalar answer with absolute tolerance $\epsilon$ leaves at
most $2\epsilon$ of variation over its possible completions. A second
receiver determines how many earlier inputs remain distinguishable.
For a finite family $X$, let $K$ be the maximum size of a subset whose
remaining answers differ by at most $2\epsilon$ under every common
future. With at most $u$ unread variable coordinates of $b$ bits each,
one-pass state satisfies $M+bu\ge\log_2(|X|/K)$. Simulating all futures
from the same state accounts for adaptive unread positions without
transmitting their addresses separately.

In a two-average construction, no individual activation or gate changes
an answer by the tolerance. Independent future signs can still reinforce
a whole row of discrepancies. At a shared deadline every fixed gate
list requires more than 50 MiB, while a pair rule fits 48.125 MiB.
A common sign allows cancellation. Keeping independent signs and
sending row sums instead of the mixed output gives a fixed schedule
below 17 MiB including the consumer. These are service-model bounds at
a chosen worst-case tolerance. The interface change relocates work.

## One output deadline

[Forced reads and a causal schedule](../notes/core/deadline-and-precision-order.pdf) · [TeX](../notes/core/deadline-and-precision-order.tex)

At a time when the remaining output capacity cannot carry both results,
some final entries must have left. If one branch still has an unresolved
gate that can change every entry, they belong to the other branch.
Intersect the inputs required by every legal choice of those entries.
Values already consumed there must remain distinguishable whenever the
unresolved branch can later expose their differences. This derives a
storage test without prescribing an intermediate allocation.

In a one-pass family with $2q$ activation tiles, half wide, and
$D=q^2$ codes per tile, a fixed gate-sample list needs at least
$\lceil(q-\ell)\log_2(2^{8D}-2^{4D})\rceil$ bits by a deadline of
$3q+\ell$ service epochs. The online rule settles one tile per pair,
preferentially the wide one, without a future mask. With $q=128$ and
1762 KiB it finishes in 384 epochs. The bound rules out every fixed
list through 401 epochs. It gives no matching schedule at 402.

Only final outputs can be transmitted, with no reread or spill. The
rule pays for recomputation. With the same dimensions and deadline,
replacing global mixing by row independence gives a fixed schedule
using at most 754 KiB. The numbers are analytical service and state
bounds. They are not measurements of a device or trained network.

## Precision and issue order

[Order choices and the memory bound](../notes/core/precision-and-issue-order.pdf) · [TeX](../notes/core/precision-and-issue-order.tex)

For each activation pattern $S$ of expensive groups, a controller can
request one of the early gate sets $J$ in a menu. The largest unavoidable
remainder $r=\max_S\min_J |S\setminus J|$ adds at least
$r\log_2(H/L)$ bits over an all-small unread payload. Here $H$ and $L$
count receiver-distinguishable block values in the two formats. The
proof allows joint compression. It uses two legal continuations toggling
one unread gate and charges every address-dependent state.

With four large tiles among eight and four early requests, the best
remainders for one, two and unrestricted choices are 4, 2 and 0.
At one deadline a format mask attains 24,832 bits of peak storage,
while any single early set requires at least 28,416 bits. The argument
extends to an interleaved scalar reduction with a hard early read budget.
The established distinction is between fixed and input-dependent logical
orders. Conditional compiler code can implement the latter. Early pooled
gates or a delayed allocation can remove the obstruction. The numbers
are a construction, with no claim about trained-network prevalence.

## Reading before release

[Packet order, uncertainty and capacity](../notes/core/reading-before-release.pdf) · [TeX](../notes/core/reading-before-release.tex)

One stream supplies both channel reductions and a matrix product.
If a common prefix can hide every allowed remaining response, the best
fixed order matches the best adaptive order for worst-case reserved
space. This requires mandatory reads, no preview and common service
costs. The gate domain matters even at identical channel support.
With orthonormal one-output responses, squared tolerance $\tau<1$
and $q$ unknown channels, a unit sum of absolute gains needs
$\lceil q(1-\tau)\rceil$ directions. A signed unit Euclidean ball needs
all $q$.

Suppose every matrix row visits the same $g$ channel groups in order.
With $D$ unread packets spanning $h<g$ groups, at least
$\lceil D/h\rceil$ matrix rows are live. A fixed interleaving attains
the bound. Compare this storage plus the remaining correction records
with leaving a whole row untouched. New work using the released memory
can make an intermediate order optimal. Without that overlap the
original reservation can dominate and remove the advantage.

For a shared normalization denominator, completed numerators can
contribute to a separate coefficient tensor. Its extra product, output
storage and transition must be priced separately. The packet theorem
alone does not establish a saving for global normalization.

## Correction budget

[Late gains and affordable corrections](../notes/core/rank-and-row-crossover.pdf) · [TeX](../notes/core/rank-and-row-crossover.tex)

Fix the prefix residual and select one spatial correction space before
the vector gain arrives. Its exact required dimension is the rank of the
concatenated possible output errors. For gains spanning channel space,
it equals the residual rank on channels with nonzero weight rows, even
for one output. For positive tolerances, a weighted concatenation gives
a necessary spectral test. For a symmetric family with one
exceptional channel among $m$ (a power of two), $b$ early message bits
and $r$ retained spatial directions, the exact condition at fractional
contrast budget $\eta$ is $2^b r \ge m(1-\eta)$. A balanced group index
and orthogonal contrasts attain it. The common mean carries no information.
This complements the [linear record test](program/COMPOSITION.md#which-early-projections-survive-a-late-vector-gate)
by fixing the prefix and varying its legal future after basis selection.

A separate bound clips the leading singular values before crediting
the largest row exceptions. This prevents counting the same correctable
energy twice. On [18 archived blocks](https://github.com/Vokerlee/tensor-inference-experiments/tree/e2837e39a86b239eade8d4021a7a1c86c316a339/reports/statistics/2026-12-22-grn-precision-crossover)
the disclosed-gain bound already excludes 16 input and 13 output
placements for the specified INT4 record at matched INT8 projection
error. The data do not establish which future gains a prefix permits.
See [application limits](applications.md#matrix-decisions).

## Placing a correction

[Reader and placement proof](../notes/core/safe-correction-before-matrix-readers.pdf) · [TeX](../notes/core/safe-correction-before-matrix-readers.tex)

For a fixed linear reader $D$, removing an orthogonal projection $P$ of
the residual never increases its output norm exactly when
$(I-P)D^TDP=0$. Starting from desired modes, close their span under
each required $D^TD$ to construct the smallest safe extension. Combine
paths to a common output before testing. Changes of nonlinear regime
require separate analysis.

Before arbitrary pointwise channel mixing, a constant correction across
positions is universally safe exactly when it is a common multiple of
the residual mean, with factor between zero and two. Independent rounding
can spoil this property. An exactly represented common binary shift
of the live sums removes at least eight ninths of the **mean component**
of squared output error. That component can vanish. If the spatial
projector has lower rank than the residual, some matrix reader receives
nonzero error and no improvement.

A padded convolution can make the same raw correction harmful. Under
independent center and unit-shift taps and at least two channels, universal
safety forces a fixed linear raw residual map to be a scalar contraction.
Correcting the logical window matrix restores the guarantee. The required
linear summaries per channel for an exact all-tap mean change from one
for circular shifts to nine for zero-padded $3\times3$ windows on a
rectangle of side lengths at least three. Implicit im2col and Winograd
can target the same corrected output in exact arithmetic. Their execution
costs and intermediate rounding differ.

## Observations and corrections

[Response and interaction proof](../notes/core/observations-and-correction-modes.pdf) · [TeX](../notes/core/observations-and-correction-modes.tex)

Fix the codes, target output and squared error. Cross two decisions,
revealing an extra statistic and allowing extra correction modes.
For a linear response, even an all-knowing controller cannot correct
the target component perpendicular to its output directions. If that
error exceeds the budget, stop refining the statistic for this action.

With arbitrary real coefficients per observation cell, a common
least-squares fit of the new response columns by the old ones in every
subcell is necessary and sufficient for the value of more information
to never decrease for any target. The test allows a different fit per
coarse cell. A failed test only establishes the possibility of overlap.
A later vector gate can make the two improvements interchangeable.

For channel gains shared over spatial positions, a contracting projection
can still preserve every gain direction. The test uses the entrywise
product of the spatial and weight Gram matrices. The archived ConvNeXt V2
comparisons show surviving effects and cancellation. They neither
establish this rank nor measure the four matched optima. Changing the
output, the legal policy class or a nonlinear regime changes the test.

## Precision before a gate

[Placement proof](../notes/core/precision-placement-for-gated-tensors.pdf) · [TeX](../notes/core/precision-placement-for-gated-tensors.tex)

Suppose a group of activations feeds both a mean-dependent multiplier
and the values that multiplier scales. A large output can force the common
reconstruction scale high enough that every small activation must use code
zero. Those small activations can still change the large output collectively.
This forces extra information across the write using only a tolerance on
the final products. A sufficiently flat gate permits ordinary rounding.

For $k$ groups of length $n+1$ interleaved in batches of $p$ after a common
first position, the stated gain and error conditions give $\Theta(k)$
side bits and $\Theta(k+p\log n)$ working bits for $n\ge3p$. The proof
reduces the final product test to
[parallel counting](../literature/papers/2024-wang-approximate-counting.md).
It fixes a bounded integer code and one multiplier per group. It allows
arbitrary computation on the complete record. Reachability of the input
family and the timing of the first writes are essential.

The implementation accumulates the gate input before discarding precision.
An error allowance for the unseen suffix can let it release the counter
before the last code slots are due. Those slots can then serve as scratch.
This recovers capacity at the cost of updates to the result array. A
dedicated accumulator, a grouped schedule and a wider stored tensor
are alternatives. No hardware throughput advantage is implied.

## State for shared reductions

[Streaming quantizer proof](../notes/core/state-for-shared-reductions.pdf) · [TeX](../notes/core/state-for-shared-reductions.tex)

One causal write emits an integer code per activation. A group of readers
checks sums of these codes. In each phase count readers with a fresh
position exclusive to each within the group. Histories that leave the same
state can accumulate different errors. The fractional parts of the inputs
force a minimum growth of that uncertainty across phases. This gives a
lower bound even when the rounding rule changes at every position.

For a tensor with side $n$ and $d$ axes, require all axis-line sums within
$B$ output steps. With fixed $d \ge 2$ and a fixed positive number of
discarded bits the optimal state scales as $\Theta((n/B)^{d-1})$ for
$2^{d-2} \le B \le n/(16d)$. The lower bound allows every fixed permutation
and independent fractional input choices. Tiled mixed differences attain
the order with adequate code range. For a fixed tolerance on means,
the admissible sum error grows with line length and a bounded tile suffices.

A single known axis permits a scalar residual if production can follow
its lines. With a fixed row scan, even a known column query can require
line storage. [Coordinate Attention](../literature/papers/2021-hou-coordinate-attention.md)
uses both means and a direct path. Computing the means before quantization
bypasses the shared-code requirement. The direct path also needs its own
quality check. Neither the network tolerance nor a cycle saving follows
from the state bound.

## Cost of a shared device

[Program construction](../notes/core/substitutions-from-graph-dependencies.pdf) · [TeX](../notes/core/substitutions-from-graph-dependencies.tex)
and [precision at publication](../notes/core/precision-at-publication.pdf) · [TeX](../notes/core/precision-at-publication.tex)

When legal program choices close under prerequisites and two demands move
in opposite directions, testing one closure per choice yields a lower cost
bound and a feasible common device. The gap is bounded by the extra peak
needed to combine individually affordable choices. For a wide-or-narrow
write with mandatory positions, the exact safe set is the union over cases
still indistinguishable at issue, extended to complete groups. Earlier
information and finer groups can each be useless alone yet useful together.
See the [design comparison](program/derivations/graph-to-precision-design.md)
for the scope of both results.

## Restoring precision

[Output tests and causal decisions](../notes/core/precision-fallback-on-graphs.pdf) · [TeX](../notes/core/precision-fallback-on-graphs.tex)

A wide value beside a narrow one can violate a tolerance that both narrow
values meet. If each final test depends on at most two binary decisions,
the rejected combinations give implications, required choices and
alternatives. Identifying decisions with identical visible histories yields
one causal constraint graph. With implications alone, reachability from the
required vertices gives the least wide policy. Alternatives may leave no
least policy. The [design consequences](program/derivations/graph-to-precision-design.md#which-decision-should-the-signal-control)
compare three implementations under the same output test.

[Family cost note](../notes/core/price-of-generality.pdf) · [Proof and counterexample](../notes/core/price-of-generality.tex)

For two independently priced integer resources, suppose every pair of graphs
admits a common device at budget B. If h is the longest internal gap in the
witnessed splits for any graph, the construction gives one device for all
graphs at cost at most B+h. When all feasible splits are intervals at the
largest pair optimum, this optimum is exact for the family. A missing
witness gives no lower bound. This result concerns one cost objective.
The next result preserves requirements over a range of capacities.

## Representative graphs

[Two-resource bound](../notes/supporting/graphs-preserving-resource-requirements.pdf) · [Proof and example](../notes/supporting/graphs-preserving-resource-requirements.tex)

Fix accuracy, deadlines and inputs. Each graph runs alone and is known
before compilation. At each of $m$ ordered memory capacities, take the
minimum transfer budget for each graph over its feasible plans, then the
maximum over the family. Assume every minimum is an integer from $0$ to
$R$ and extra capacity can be left unused. For an integer allowance
$d\ge 0$, at most $\min(m,\lfloor R/(d+1)\rfloor)$ graphs suffice to
preserve this maximum within $d$ transfers at **every** capacity.
The bound is sharp even with at most two choices per graph.

The proof selects a worst graph at the largest capacity still violating
the allowance. Its cost also bounds all smaller capacities from below.
Each subsequent selection raises that bound by at least $d+1$.
This limits the number of witnesses retained once the costs are known.
Deriving those costs without exhaustive search remains open.

## Choosing a memory bound

Start with the **legal continuations** of a prefix. A common future
that forces opposite answers separates two states. A controller also
has to update its state as each new symbol arrives. The [graph argument](#graph)
explains why solving the final decision at isolated cuts can miss this cost.

The table gives optimal peak bits up to additive constants for deterministic
one-pass controllers with public time and unrestricted transition work.
Logs are base two. Symbols come from fixed finite alphabets. All combinations
across steps are legal. A shared activation contributes one joint symbol.
$N$ counts symbols per group unless separate lengths $N_j$ are given.
Open the linked result for its precise hypotheses.

| Input order and decision | Quantity to determine | Peak bits |
|---|---|---|
| [One joint stream](#decision-directions) | Rank $r$ of directions visible to the decision on the joint support | $r\log N$ |
| [Fixed number of phases](#conditional-order) | Rank $r_j$ during phase $j$ conditional on the completed groups | $\max_j r_j\log N_j$ |
| [Sufficiently many cyclic visits](#cyclic-reductions) | Joint decision rank $r$, largest projected group rank $h$, visits $m$ per group | $h\log N+(r-h)\log m$ |
| [Integer sums and separating queries](#resolution-between-visits), $m\ge2$ | Joint and largest group span dimensions $r,h$, visit length $B=N/m$ | $r\log N-(r-h)\log(1+\gamma B)$ |
| [One residual test](#one-residual-test) after scalar reductions | Largest packing $W$ of slopes and offsets perpendicular to them | $\log N+\log W$ |
| [Quadratic score and one residual](#quadratic-decisions) | Phase exponent $s$ and zero-slope test $j$, $Q=1/\gamma$ | $\log N+s\log Q+j\log(1+\log Q)$ |
| [Nonlinear graph with matching bounds](#moving-decision-boundaries) | $k$ active directions and $r$ past parameters exposed at the peak phase | $k\log N+r\log Q$ |

The first three rows hold at sufficiently small **fixed** positive margin
$\gamma$. In each, a finite family of continuous scores must have zero
sets with empty relative interior. The fourth allows shrinking margins
under uniform separation and regularity conditions. The fifth uses
$1/N\le\gamma\le\gamma_0$, a function affine in each input separately
and a slope norm bounded away from zero. The sixth allows squares and
zero slopes under the same margin range and ternary input grid.
The final row uses the same range and a fixed number of ternary vector
groups. It requires both a local lower bound and a matching description
on all legal inputs.

**Where the answers agree**

- At $m=N$, one cycle takes one symbol from each group. Buffering that
  fixed tuple takes constant extra bits. Conversely a tuple can be fed
  to a cyclic controller in order. When only the sum matters, each sum
  symbol can be expanded using any fixed legal decomposition. Both
  descriptions give $r\log N+O_\gamma(1)$.
- At fixed margin, $1+\gamma B$ is within constant factors of $B$.
  Substitution in the fourth row recovers the third wherever both sets
  of hypotheses hold and the ranks coincide.
- In the last row a fixed margin makes $W$ bounded. One scalar counter
  then suffices up to constant extra bits. At increasing accuracy the
  [sum of products](#one-residual-test) separates orders tied by the
  fixed-margin coefficient. Removing the residual can even make the
  answer constant. A graph drawing alone cannot determine the bound.

These comparisons check consistency of the derivations. Exact finite
widths, work per update and the cost of making a different order available
remain separate questions. See [limits and counterexamples](limitations.md).

## Graph

[Successive cuts](../notes/core/decision-memory-across-cuts.pdf) · [Proof](../notes/core/decision-memory-across-cuts.tex)

A valid summary must both permit a legal final answer and support each
future update. The two-cut construction makes the penalty for minimizing
the cuts independently arbitrarily large. Under additional regularity
hypotheses the same note gives simultaneous leading bounds. This distinction
motivates looking for a matrix case with an explicit causal construction.

## Observation

[Work before storage](../notes/core/observation-work-and-bits.pdf) · [Proof](../notes/core/observation-work-and-bits.tex)

Take the maximum of zero and $n$ coordinates in the continuous cube
$[-1,1]^n$, with the single fixed threshold and margin specified in the note.
Allow affine maps, nonlinear gates whose direct input rows span at most
$w<n$ dimensions, and parallel interval fields. Exactly $n-w$ stored bits
are needed in that model. A direction invisible to the gates forces enough
fields to distinguish threshold crossings. Pairwise maxima and threshold
bits attain the bound. The parameter $w$ measures rank, not hardware ticks.

## Matrix memory

[Threshold profile](../notes/core/matrix-threshold-memory-profile.pdf) · [Proof](../notes/core/matrix-threshold-memory-profile.tex)

Write a matrix result as $Ax+By$ with prefix $x$ and future $y$. Require
acceptance up to Euclidean radius $r$ and rejection above $r+g$. In the
[graph convention](foundations.md#common-futures) this sets $u=r+g$.
The radius stays fixed as $g$ shrinks. For a fixed finite order, independent
compact convex block domains containing a neighborhood of zero, arbitrary
deterministic updates and no reread, the minimum at each cut is

$$
b(g)=k\log_2(1/g)+O(1).
$$

One causal encoder attains the leading terms together. The projection of
the prefix onto the future span has dimension $\operatorname{rank}(A^\top B)$.
Its orthogonal remainder can contribute one extra length. The coefficient
also depends on reachable crossings. A constant test or an absent future
span gives zero. With a one-dimensional future, one projected dimension
and a nontrivial remainder, the second dimension counts only when both
crossings can be reached in the interior as specified in the proof.
[Finite input grids](../notes/supporting/two-resolutions-of-matrix-decisions.pdf)
require a separate analysis.

## Order

[Order and receiver](../notes/core/matrix-order-and-vector-receiver.pdf) · [Proof](../notes/core/matrix-order-and-vector-receiver.tex)

For $T$ repetitions of each of $d$ basis vectors, permute the operands
together. The exact product stays fixed. The following entries are
asymptotic **peak state counts** up to factors depending on fixed $d$.
Take the binary logarithm and round up for fixed-width bits.

| Test at radius 1/4 | Interleaved coordinates | Grouped coordinates |
|---|---|---|
| Maximum absolute coordinate | $(T^2/g)^d$ | $T^2/g$ |
| Euclidean length | $(T^2/g)^d$ | $T^2/g^2$ |

Here $d\ge2$, $T\ge8$ is divisible by four, $0<g\le1/32$ and each input
ranges independently over $[-1,1]$. Grouping lets a completed coordinate
contribute to a downstream reduction. The bound assumes the chosen order
is supplied. Reordering a live tensor can cost storage and time.

## Roundoff

[Retained directions](../notes/core/retained-directions-and-roundoff.pdf) · [Proof](../notes/core/retained-directions-and-roundoff.tex)

Fix the update that rounds retained projected coordinates to a uniform
nearest grid and keeps discarded squared length exactly. For inputs in
the Euclidean unit ball, two constructed matrix families match in the
singular values of every prefix–suffix cross block. Yet the largest safe
grid steps scale as $g/\sqrt{T}$ and $g/T$ for small margins. Alignment
across updates changes how errors combine. This comparison constrains
that update only. The next comparison changes the accounting to include
all persistent state and allows a different update.

## Optimal memory

[Interaction duration and panel choice](../notes/core/optimal-memory-and-interaction-duration.pdf) · [Proof](../notes/core/optimal-memory-and-interaction-duration.tex)

Reuse the two matrix families above. A controller sees $T$ real scalars
once, with squared input norm at most one. Test the output norm at radius
$1/2$ with margin $g$. Permit arbitrary deterministic updates and charge
every bit retained between scalars. For sufficiently large $T$ and small
positive $g$, the optimal peak counts are as follows.

| Required decision | Peak states, up to constant factors |
|---|---|
| Only neighboring coordinates interact | $T/g^2$ |
| Earlier coordinates keep interacting with the suffix | $T^2/g^2$ |
| A bit selects one of these two panels before input | $T^2/g^2$ |
| That bit first arrives after the shared input | $T^3/g^4$ |

In the adjacent case, a large recent input consumes more of the bounded
input energy. The encoder can then spend more absolute rounding error on
the energy register. The resulting scale-dependent fields include their
metadata. For the lower bounds, histories sharing a state must continue
to permit a common answer. Following their uncertainty over many cuts
shows that a late selector can force essentially the sum of the two bit
budgets even though only one answer is needed.

For a known disclosure time after $k$ scalars, the
[partial deadline bound](../notes/supporting/partial-panel-deadlines.pdf)
identifies two ways to keep the early order of memory.
The joint state fits when $k^3\le T^2g^2$. Alternatively, when $k$ is below
a small constant times $Tg^2$, the weak interactions accumulated since the
first scalar can be omitted within the margin. Keep the first contribution
and the sum of squares. For $k\ge4$ above a sufficiently large multiple of
$Tg^2$ the peak has order $T^2/g^2+k^3/g^4$. At comparable delays the
exact transition remains open when these terms differ in order.
See the [derivation](../notes/supporting/partial-panel-deadlines.tex)
for the first three cuts and the assumptions inherited from the matrix pair.

The result also transfers to an orthogonal residual followed by RMS
normalization with the transformed thresholds in the proof. A rotation
that makes the tests identical removes the late-choice penalty. The bounds
concern persistent bits. They leave the cost of field packing, coefficient
access and achievable throughput open.

## Public hints

[Receiver and hint timing](../notes/core/receiver-and-hint-timing.pdf) · [Proof](../notes/core/receiver-and-hint-timing.tex)

For a separate class of graphs, independent input blocks contribute to a
common sum scaled by $1/T$. A sequence of public messages narrows the possible
panels. At a node with deadline $k$, stack the linear projections that its
remaining downstream operations can distinguish. Let $r$ be their joint rank.
With input grid step $1/N$ and decision margin $g$, that node contributes
a state count of order

$$
\left(1+\min\{kN,k^2/(Tg)\}\right)^r
$$

when $k$ exceeds a sufficiently large constant times $Tg$. Take the maximum
over the nodes, including the final receivers. Deadlines below a sufficiently
small multiple of $Tg$ can be skipped. The constants leave an intermediate
range unresolved. On continuous inputs omit the $kN$ term.

This result assumes a fixed disclosure tree, independent future requests,
Lipschitz losses and reachable common continuations exposing projection gaps.
Finite inputs also require rational row spaces. Centering can remove a
direction, and restricting the residual can remove the distinguishing
continuations. The [finite example](applications.md#panel-hints) resolves a
rank tie by counting exact answers. The quadratic-energy families in the
[preceding result](#optimal-memory) require their own analysis.

## Activation-dependent routing

[Which comparisons survive normalization?](../notes/core/activation-dependent-routing.pdf) · [Proof](../notes/core/activation-dependent-routing.tex)

Replace the [public choice](#public-hints) by a comparison inside the graph.
After $k$ blocks the largest of $p$ contrast sums wins, with a secondary
sum breaking ties. LayerNorm removes the common shift from the numerical
output. Its role in selection survives if tied contrasts can drift apart.

Draw an edge between branches whose subsequent increments can differ by
more than the decision band $b$. With full independent prefix support and
a late residual that can expose the threshold, retaining all contrast sums
and only within-group secondary differences works exactly when no edge
crosses groups. A spanning forest supplies the needed comparisons.

For fixed $p$, binary contrast updates, ternary secondary updates, at most
$k$ further blocks and $0\le b\le\lfloor k/10\rfloor/(4p)$, suppose each
edge can separate in either direction. If there are $c$ connected components,
the optimal deterministic peak state takes

$$
(2p-c)\log_2 k+O_p(1)\quad\text{bits}.
$$

The lower bound counts distinguishable differences and the cost of updating
a common sum in each component over time. It covers arbitrary joint encoders.
For one-sided differences, using only two-way edges gives a lower bound
and using all edges gives an upper bound. The [finite tests](applications.md#activation-routing)
separate the cost of producing a hint from the cost of using it.

## Directed margins

[Joint state and directed margins](../notes/core/joint-state-and-directed-margins.pdf) · [Proof](../notes/core/joint-state-and-directed-margins.tex)

The [difference graph](#activation-dependent-routing) leaves a gap for
one-sided updates. For two branches let $g$ and $\ell$ be the maximum
and minimum legal differences $U_0-U_1$ after selection. Orient the
branches so $g>b$. With $R=\lfloor k/10\rfloor\ge1$ and integer band
$0\le b\le R/4$, define

$$
E=g-b,\qquad H=\max(0,\min(b,b+\ell)),\qquad Q=1+\lfloor H/E\rfloor .
$$

At the cuts used in the proof, two distinct comparison keys sharing a
state require an offset of at least $E$ in the accumulated contrast.
The total offset across keys cannot exceed $H$. Thus one state serves
at most $Q$ keys. Counting the states needed over time for each key
gives a lower bound. Combining one contrast with the secondary difference
in the same integer gives a matching update. The minimum peak count is
$\Theta(k^3/Q)$ for the final decision.

For $k=100s$, $b=s$ and $L=s+1$, allowing either branch to gain $L$
over the other gives cubic growth. Allowing only branch zero to gain
$L$ or both to stay equal gives quadratic growth. Requiring the exact
route or maintaining independent encoders restores cubic growth.
This concerns a worst-case decision over specified inputs. It does
not estimate savings on a trained graph.

## Joint compatibility

[Can a single streaming state serve several downstream responses?](../notes/core/joint-compatibility-of-receiver-responses.pdf) · [Proof](../notes/core/joint-compatibility-of-receiver-responses.tex)

Change the schedule of the [two-branch problem](#directed-margins).
The key $i$ arrives first. A level $h$ accumulates over $R$ steps, then
a context $w$ determines the response $F_i(w)$. The decision tests
$h+F_i(w)$ plus a late residual. The response can include nonlinear
operations, provided the accumulated level enters additively.

For each ordered pair compute $D_{ij}=\max_w(F_i(w)-F_j(w))$.
Shifts $a_i$ under a common label must satisfy
$a_j\ge a_i+D_{ij}-b$ at tolerance $b$. The classical cycle condition
says they exist exactly when every directed cycle has average excess
at most $b$. The shifts then give an encoding that retains the group
and the level minus its shift. Counting how many keys one state can
serve over time gives the complementary memory bound.

With $n$ keys, the largest tolerance needed across pairs can understate
the joint tolerance by a factor of $2(1-1/n)$ before integer rounding.
The proof gives a sharp matrix example. Two families have the same
optimal tolerance $n$ for every pair. At that tolerance one permits
all keys to share a counter and the other permits at most two per
state. For $R\ge8n$ their peak state counts are $\Theta(R)$ and
$\Theta(Rn)$ respectively. The counterexample concerns offsets chosen
separately for each pair. With fixed offsets, testing every pair suffices.

## Monotone receivers

[How a nonlinear receiver determines memory during a reduction](../notes/core/monotone-receivers-and-streaming-memory.pdf) · [Proof](../notes/core/monotone-receivers-and-streaming-memory.tex)

Put the sum inside a nonlinear operation. Consider $N$ binary inputs and
a downstream test that forces acceptance at low totals and rejection at
high totals. A late context can change the thresholds. Record a pair
$(x,y)$ in $D$ if some common context forces opposite answers at totals
$x$ and $N-y$. The conflict region $D$ is downward closed.

For each downward closed cover $E$ of $D$ in the nonnegative integer
triangle $x+y<N$, count the minimal points $c(E)$ of its complement.
Let $P$ be the smallest possible maximum of $c(E)$ and $|E|/N$.
The optimal deterministic peak state count $S$ satisfies

$$
P\le S\le18P .
$$

Each state can exclude at most one new grid point per input. Conversely,
a schedule for adding points gives an update rule. The proof constructs
a schedule and gives a recurrence for selecting a cover. A clipped log
ratio and a square conflict region show why area alone can miss an
unbounded memory cost.

For $N$ divisible by four, apply ReLU to the sum minus $N/4$. Accept
at zero and reject at outputs at least $N/2$. Every isolated cut needs
at most one bit with access to the entire prefix. Over the whole stream
the optimum is $\log_2 N+O(1)$ bits. Exact blocks of $B$ terms reduce
the boundary cost to $\log_2(N/B)+O(1)$ bits for $B$ dividing $N$.
This excludes the block adder. For several keys the note gives an exact
interval update test. The area bound applies to the single-count case.

## Normalization context

[When does learning the normalization context earlier save memory?](../notes/supporting/context-timing-and-normalized-reductions.pdf) · [Proof](../notes/supporting/context-timing-and-normalized-reductions.tex)

Keep the binary reduction and [monotone test](#monotone-receivers).
A public parameter is available either throughout the stream or only
at the final query. With $m$ parameters, the largest possible ratio of
late to early peak state counts is of order $\min(m,1+\log N)$.
The late controller must handle the union of the conflict regions.
Rectangles spanning different scales attain the bound.

For a single nonnegative coordinate of RMSNorm, absorb the other
coordinates and the stabilizer into a positive side norm $z$.
After a fixed rescaling the score for total $s$ is
$s/\sqrt{s^2+z^2}$. The threshold remains late in both cases.
For any set of legal side norms and any common ambiguity band, two
rectangles cover the union of conflicts with area bounded by a constant
times the largest individual area. Consequently early disclosure saves
at most a constant number of bits in the worst case.

The range of legal inputs can matter much more. At fixed score tolerance
strictly between zero and one and $0<z\le Z$, both state counts are
$\Theta(1+\min(N,Z))$, with constants depending on the tolerance.
This is a storage bound for a single coordinate in real arithmetic.

## Decision directions

[What must survive a shared matrix input?](../notes/core/shared-inputs-and-decision-directions.pdf) · [Proof](../notes/core/shared-inputs-and-decision-directions.tex)

At each of $N$ steps a vector comes from the same finite alphabet.
Every sequence is legal. A finite set of late queries tests continuous
scores on the mean. Assume each zero set has empty relative interior.
A direction is invisible if no chord parallel to it in the convex input
support has strictly opposite scores under a common query. Such directions
form a subspace $K$. Write $D$ for the linear forms vanishing on $K$.

For a sufficiently small fixed positive decision margin the optimum
takes $r\log_2 N+O(1)$ bits, where $r=\dim D$. If a label must certify
all combinations admitted by a finite menu of linear intervals within
the convex support, replace $r$ by the smallest number of menu forms
whose span contains $D$. This counts directions after restriction to
the joint support. The lower bound allows joint encoding at every update.
The leading coefficient can be restored by adding a basis for the
directions missing from the span of menu forms already in $D$.

On the binary square, a threshold on the row difference has coefficient
one for the decision and two for coordinate interval certification.
For a [normalized coordinate](#normalization-context) with both rows
accumulated, the tested curved boundary gives coefficient two on the
square and one when both rows read the same input. Each row has the
same marginal range in both examples. The plateaus, horizons and
changing margins outside the theorem require separate analysis.

## Cyclic reductions

[How often must a reduction return to the same group?](../notes/supporting/memory-under-cyclic-reductions.pdf) · [Proof](../notes/supporting/memory-under-cyclic-reductions.tex)

Let each group supply $N$ symbols over $m$ visits, with $N/m$ consecutive
fresh symbols per visit. Keep the [decision directions](#decision-directions)
of the total of the group means. Their joint rank is $r$. Project the
variation of each group onto those directions and take the largest
resulting rank $h$. For a sufficiently small fixed positive margin and
sufficiently many cycles the optimal state cost is

$$
h\log_2 N+(r-h)\log_2 m+O(1)\quad\text{bits}.
$$

An encoder can use a coarse total across visits and a finer accumulator
for the active group. The lower bound charges uncertainty accumulated
while each group waits for its next update. It allows arbitrary recoding.

With one visit, order can change the exponent. For a scalar gate $x$
and a $d$-component vector $y$, test the sign of a polynomial in $x$
whose coefficients are $y$. Reading the complete gate first takes
$\Theta(N)$ states. Reading the vector first or splitting both groups
over two cycles takes $\Theta(N^d)$ for fixed $d\ge2$. The same
inputs and output test apply throughout.

## Conditional order

[Which reduction should be completed first?](../notes/core/conditional-dimensions-and-input-order.pdf) · [Proof](../notes/core/conditional-dimensions-and-input-order.tex)

For a fixed number of groups, let $N_j$ be the length of group $j$.
Each group supplies a mean of symbols from a finite alphabet. All
combinations are legal. A continuous score of these means determines
the answer at a sufficiently small fixed positive margin. Every zero
set must have empty relative interior.

After the groups in $A$ have arrived, fix their means and compute the
[decision dimension](#decision-directions) of the current group $j$,
allowing all later means and queries as common continuations. Let
$r_j(A)$ be the largest such rank over prefixes on which the remaining
zero sets have empty relative interior. As all lengths grow, the optimal
peak cost for order $\pi$ is

$$
\max_j r_j(A_j(\pi))\log_2 N_j+O(1)\quad\text{bits},
$$

where $A_j(\pi)$ is the set completed before $j$. The upper bound
requires only a finite set of representatives of earlier means at
fixed tolerance. A careless representative can turn a forced sign
into a zero, as in $(x-z)^2(y-1/2)$ when the stored value of $x$
equals the later $z$. The proof preserves open regions where the
opposite sign cannot occur.

More completed groups cannot increase the conditional rank. For freely
permutable groups, choosing a remaining group of least current
$r_j(A)\log_2 N_j$ minimizes the displayed leading term. The constants
can depend on the margin and number of groups. A growing number of
visits needs the [cyclic argument](#cyclic-reductions).

## Resolution between visits

[When does tighter accuracy erase the memory benefit of grouping?](../notes/supporting/resolution-and-return-frequency.pdf) · [Proof](../notes/supporting/resolution-and-return-frequency.tex)

The [fixed-margin law](#cyclic-reductions) hides constants that can grow
when the margin shrinks. For a uniform bound take fixed finite integer
alphabets containing zero and all combinations of inputs. Assume uniformly
Lipschitz scores and late queries that force opposite answers whenever the
mean vectors differ by more than a constant times the margin $\gamma$.
A late threshold on any requested coordinate is one such interface.

For $m\ge2$ visits of length $B=N/m$ per group, let $r$ be the dimension
of the combined input span and $h$ the largest individual group dimension.
At sufficiently small positive margins, including margins varying with $N$,
the optimal peak cost is

$$
r\log_2 N-(r-h)\log_2(1+\gamma B)+O(1)\quad\text{bits}.
$$

The upper bound rounds the accumulated vector at visit boundaries.
Integer residues within a visit vary only along the active directions.
The lower bound counts how far inactive directions can drift while
another group updates. At bounded $\gamma B$, grouping saves at most
a constant number of bits compared with exact sums. For one visit the
cumulative span at each group matters. Two orders tied at fixed margin
can then have different exponents as the margin shrinks.

A controller facing one fixed nonlinear test may lack the separating
queries. The [conditional dimensions](#conditional-order) address that
case at fixed margin and a fixed number of phases.

## One residual test

[What can share the running counter?](../notes/supporting/memory-of-future-responses.pdf) · [Proof](../notes/supporting/memory-of-future-responses.tex)

A fixed number of scalar means arrive in separate groups of $N$ ternary
symbols each. Compare $H$, affine in each mean separately and bounded in
magnitude by $1/2$, with one last ternary mean $z$. The only score is
$H-z$. For a given past, tabulate $H$ at the vertices of the remaining
inputs as $b+t d$, where $t$ is the current mean. Assume the norm of
the slope vector $d$ is uniformly bounded below by a positive constant.

A component of $b$ parallel to $d$ can become an initial offset of the
counter for $t$. Keep the slope and the perpendicular component of $b$.
For each phase count the largest number of such pairs more than $\gamma$
apart in Euclidean distance. Let $W$ be the maximum count over phases.
For $1/N\le\gamma\le\gamma_0$ with sufficiently small fixed $\gamma_0$,
the optimal peak cost is $\log_2 N+\log_2 W+O(1)$ bits. A common suffix
of either sign exposes differing slopes, and the final residual turns
a response difference into opposite decisions. Counting across cuts
forces the extra factor $N$ in the number of states.

For $H=\sum_{i=1}^{k}(2+x_i)(2+y_i)/(18k)$, let $w$ be the largest
number of pairs with only one input completed. Then $W=\Theta(\gamma^{-w})$.
Reading partners consecutively gives $w=1$. Reading all first factors
before any partners gives $w=k$. For a scaled additive sum all orders
have $W=1$. At fixed margin all these cases agree with the
[conditional dimension bound](#conditional-order). This proof needs
neither independent queries on past coordinates nor a cost model for
transition logic. Its constants can grow with the number of groups.

## Quadratic decisions

[How much memory does a quadratic decision require?](../notes/core/quadratic-decisions-and-vanishing-slopes.pdf) · [Proof](../notes/core/quadratic-decisions-and-vanishing-slopes.tex)

Consider $H-z$ with a fixed quadratic or lower-degree $H$ bounded in
magnitude by $1/2$. Each input, including the independent final $z$,
is the mean of a separate group of $N$ ternary symbols. At tolerance
$1/N\le\gamma\le\gamma_0$, write $Q=1/\gamma$. Each phase contributes
a pair $(s,j)$. Take the lexicographic maximum, including $(0,0)$ for
the final comparison. Optimal peak states have order

$$
N Q^s (1+\log Q)^j .
$$

A square or interaction with a future input fixes a way to shift the
current counter. Count independent affine coefficients remaining after
that shift, plus one if the scalar offset still varies at fixed coefficients.
With only a scalar slope, count the rank of the slope and the coefficients
of future inputs. Here $j=1$ precisely when a nonconstant slope reaches
zero, the zero slice retains the full remaining rank and an independent
offset varies on that slice. Otherwise $j=0$. Each scale of small slopes
can require a different set of states because the counter absorbs less
offset as the slope decreases.

For $H=(a+xt+ty)/6$ the orders $x,a,t,y$ and $x,t,a,y$ both have
real cut ranks $1,1,1$. Their peak pairs are $(2,0)$ and $(1,1)$.
Only the first must keep the independent offset $a$ while the effect of
$t$ still depends on $y$. This distinction also separates the bit budget
from [exact algebraic width](../literature/papers/2025-ramya-roabp-order.md).
The proof gives a subset recurrence for choosing the order. It does
not charge transitions or price the rearrangement of operands.

## Moving decision boundaries

[What can the rest of a tensor graph distinguish?](../notes/core/decision-boundaries-and-streaming-memory.pdf) · [Proof](../notes/core/decision-boundaries-and-streaming-memory.tex)

Choose a phase and vary the remaining inputs in ways available to both
histories. Each such choice may expose a threshold in a later scalar.
If those thresholds move independently with $r$ past parameters and
$k$ active partial sums on one regular patch, the controller needs at
least order $N^k Q^r$ states, $Q=1/\gamma$. Each independent past
parameter needs resolution proportional to the margin. Active sums
must survive repeated updates, which can require full counters.

For an upper bound find a representation of each remaining response
by a bounded summary and a shift of fixed lattice counters. One patch
suffices for the lower bound. The representation must cover the whole
domain. When these tests match, they give the optimal order. Cases
where [many scales contribute](#quadratic-decisions) need a separate proof.

For $\|au+Bt\|^2/C-z$ read scalar $u$, vector $t$ and scalar $z$ in
that order. Scale the square into $[0,1/2]$. For rational $B$ of rank
$k\ge1$ the cost is $\Theta(N^k)$ states if $a$ lies in its column
space and $\Theta(N^k Q)$ otherwise. Only the squared length of the
orthogonal component must survive separately.

For the idealized normalizations in the proof, take at least five
scalar groups. An independent comparison input comes last where used.
All entries are tight asymptotic orders of peak states.

| Required decision | Selected coordinate first | Selected coordinate last before comparator |
|---|---|---|
| RMS normalized coordinate versus independent input | $NQ^2$ | $NQ$ |
| Centered normalized coordinate versus independent input | $NQ^3$ | $NQ^2$ |
| Compare two coordinates sharing either denominator | $N$ | $N$ |

With the selected coordinate first, replacing the independent input
in the RMS example by the constant $1/2$ gives $\Theta(NQ)$ states.
Every probe in that proof uses a remaining network input. These are
bounds for the stated decisions on ideal arithmetic. They give no
measured bit allocation or cycle count on a trained network.

## Finite product bounds

[How many unfinished products can a counter support?](../notes/supporting/finite-memory-bounds-for-open-products.pdf) · [Proof](../notes/supporting/finite-memory-bounds-for-open-products.tex)

For the [shifted product family](#one-residual-test), take four pairs,
$N=2^{16}$ and $\gamma=1/N$. When all first factors come first,
any controller needs **at least 45 bits**. When partners arrive together
in consecutive groups, **40 bits suffice**. Each statement concerns
fixed-width persistent state for the same final comparison. Neither
number is an estimate of silicon area.

The proof bounds the spacing of possible first factors by changing
one future partner at a time. At each closing phase the upper construction
initializes the counter with the running total divided by a stored factor.
That factor lies in $[1,3]$. The argument bypasses the response table
and uses the earlier moving-minimum principle. This is a second analytic
derivation, with no numerical validation claimed.

## Parallel counts

[How many parallel counts need full counters?](../notes/supporting/parallel-counting-and-tolerance.pdf) · [Proof](../notes/supporting/parallel-counting-and-tolerance.tex)

At each of $n$ positions all $k$ binary coordinates arrive together.
Require all counts at the end with worst-case additive errors $\delta_i n$,
where $0\le\delta_i\le1/2$. For fixed parameters write
$A=\sum_i(1-2\delta_i)$. When $A$ is nonintegral the optimal peak
number of deterministic states is $\Theta(n^{\lceil A\rceil})$.
A schedule counts selected intervals exactly, rounds completed pieces
and substitutes midpoints for the rest. The lower bound counts how
many coordinates must simultaneously match a state minimum. Integer
$A$ with fractional observation requirements can leave a one-power gap.

For $k=2$, $n=12m$ and error $n/3$, count the first coordinate in
the first half and round its count to the nearest of $m,3m,5m$.
Keep that label and count the second coordinate in the second half.
Add $3m$ to each estimate for its ignored half. The worst errors are
$4m$ and $3m$ with at most $3(6m+1)$ states. This contradicts the
stronger quadratic width proposed as a question in [Wang's preprint,
Open Problem 5.7](../literature/papers/2024-wang-approximate-counting.md).
It is consistent with the paper's proved lower bound. Priority for
this observation has not been established.

This contract is also equivalent to supporting any terminal coordinate
and threshold with the strict conventions in the proof. A fixed nonlinear
test may expose fewer distinctions. The known horizon and size of the
tolerances are essential to the schedule.

## Commitment and fallback

[Can a precision decision be made in time and still be executed?](../notes/core/precision-commitment-and-fallback-memory.pdf) · [Proof](../notes/core/precision-commitment-and-fallback-memory.tex)

For a late decision, each continuation may have its own legal answer.
At commitment one action must work for all remaining continuations.
Suppose the score is $H(x)-\sum_i z_i/N$, with $|H|\le1/4$ and
independent ternary symbols $z_i$. At margin $\gamma$ both sufficiently
safe admissions and sufficiently unsafe rejections are mandatory.
If a fraction $\rho$ of the symbols is still unseen, the effective
margin at commitment is exactly $\gamma-\rho$. When $H=0$ is attainable,
$\rho\ge\gamma$ makes the contract impossible even with all past data.
At $N=1024$ and $\gamma=1/512$ this separates two missing symbols from
one. Allowing unconditional wide fallback changes impossibility into
a loss of opportunities to admit the narrow path.

For small positive effective margin, suppose rejection requires one
of $M$ distinct payloads from the primary input without rereading it.
If $U$ is the peak state count needed to prepare a sufficient primary
label, optimal peak state over both streams is $\Theta(\max\{U,NM\})$.
A possible rejection keeps payloads distinct while the budget itself
requires a running counter.

For a matrix error $Y=au+Bt$ use $H=\|Y\|^2/C$ scaled into $[0,1/4]$,
fixed rational coefficients, rank $k\ge1$ of $B$ and $e=1$ if $a$ is
outside its column space, zero otherwise. Scalar $u$ and $d$-vector $t$
come from separate groups of $N$ ternary steps. Put
$Q=\min(N,1/(\gamma-\rho))$. The proof realizes this comparison as a
squared error test on a pair of quantized branches.

| Output required on rejection | Optimal peak states |
|---|---|
| Action alone | $\Theta(N^k Q^e)$ |
| Exact primary product | $\Theta(N^{k+e+1})$ |
| Every original primary symbol | $\Theta(N\,3^{(1+d)N})$ |

The last row is linear in input length when measured in bits. The
middle row may involve computing a reference product. These are three
different execution requirements. They confer no measured speedup.

## Last read

[When can a vector consumer read the matrix pipeline's working storage in place?](../notes/supporting/reuse-between-matrix-and-vector-stages.pdf) · [Proof](../notes/supporting/reuse-between-matrix-and-vector-stages.tex)

The [fallback question](#commitment-and-fallback) determines which information
has to remain available. Once its representation is fixed, every reader of
a particular address gives a deadline for safe reuse. Include fallback reads
and transfers. A later operation on a different buffer can still interfere
by sharing a service unit.

For $B$ tiles, $k$ matrix issues per plane per tile and a dedicated
in-order consumer taking $q$ ticks per pair, the working pair can serve as
the completed pair when $Bk\ge 1+q+(B-1)(q-1)$. This uses a one-tick
closing update, initially idle service and the unbuffered weight-major
order in the proof. Consecutive arrivals attain the bound. Read conflicts
between different addresses require a separate check. See the
[convolution application](applications.md#in-place-inverse).
