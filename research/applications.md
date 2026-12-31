# From a claim to the experiments

[Research map](README.md) · [Find notes by report](evidence.md) · [Quantitative comparisons](../code/README.md) ·
[Experiment sequences](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/comparisons.md) · [Archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/catalogue/README.md)

Each section links a principle to a comparison. The examples test its
practical relevance. The [mathematical results](results.md) stand on
their derivations. Follow the first report for the original conditions
and the last for what changed.

## Equal zero skips on two decoders

[Matched schedules](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/316aa069f8190b3352ec3ad2b51ff0585d7f221a/reports/statistics/2026-12-31-cyclic-issue/README.md) · [Access](results.md#when-one-output-determines-the-entire-digit-array) · [Tolerance law](results.md#from-an-activation-error-budget-to-a-lane-graph)

On exact W4/U4 tasks with eight groups, cyclic access to five
groups per lane needs 8,628,004 and 8,681,534 modeled ticks
for TAESD and TAESDXL. Grant free zero skipping, perfect merging
and a free per-tap choice of four fixed layouts. Their lower
bounds remain 9,795,907 and 9,872,076. All 20 image totals
favor cyclic issue. The first run failed a terminal digest.
The diagnostic rerun matched all 20 outputs and 400 layer
labels. Cross-host reproducibility remains unresolved.

The separate column schedules are much closer. At nine extra
ticks per tap cyclic issue wins, at ten it loses on both.
Wider native digits win in this model. No measured latency
or improvement over all possible layouts follows.

Separately, with at most four hard groups and a receiver
budget of six code units, the theoretical minimum falls
from 40 to 24 links. Neither that cap nor that tolerance
is assumed for these decoder replays.

## Five resident groups per lane

[Temporal equivalence](results.md#when-one-output-determines-the-entire-digit-array) · [Static antecedent](../literature/papers/2017-zhang-multiset.md)

For eight groups each requesting zero, one or two digits,
the minimum of 40 links for one result is already a multiset
batch-code bound. The same 40 links guarantee the entire
two-slot schedule. Give group j access to lanes j through
j+4 modulo eight. Rank active digits by group and rotate.
An extra 24 links buy no better worst-case issue rate.
At 39 links some repeated request needs at least 8n/7 ticks
for n outputs. This applies to the complete code domain.

The weight-copy design takes 10 KiB per tap instead of 16 KiB
for full replication. It needs two independently computed
assignments and a one-tick update of the remaining mask.
Storage with broadcast and delays of that path are separate.

## When a pooled array can replace corrections

[Slot theorem](results.md#the-slot-cost-of-ordered-and-bypass-digit-issue) · [Measured task counts](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/f867865ee68019f8675a3acb940c31ac3b05fb9a/reports/statistics/2026-12-31-grouped-digits/README.md)

On the same W4/U4 inputs fix eight adjacent groups and let
all eight lanes read any resident group. Skip zero subgroups.
The one-write construction gives at most 8,848,540 and 8,959,354
modeled ticks versus 8,920,390 and 8,991,912 for separate
columns. The upper bounds include 216 extra startup ticks per
layer and six additional ticks per tap. These are allowances,
not measured latencies. They require a new mapping, two input
records at once, an indexed return and a segmented reduction.
No per-tap layout oracle is used to execute the schedule.

The comparison rules out a universal need for the column path.
It leaves open how much connectivity the construction requires
and whether zero suppression alone changes the choice.

## Independent issue in two decoders

[Matched schedules](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/f867865ee68019f8675a3acb940c31ac3b05fb9a/reports/statistics/2026-12-31-grouped-digits/README.md) · [Proof](results.md#reordering-channel-groups-under-a-fixed-return-budget)

On the selected W4/U4 convolutions the column route needs
8,920,390 and 8,991,912 modeled ticks including one ordered
write. It saves 17.82% and 17.43% against choosing the best
of four finite group layouts per tap on TAESD and TAESDXL.
Even unlimited queues and free merging leave gaps of 10.53%
and 10.49%. A spatial permutation cannot reduce the most
loaded group's total. All 83,230,720 integer sums match in
each layout. These are service estimates on the same images.

Giving every column access to any group and skipping zero
subgroups lowers the work floor below both column schedules.
Whether this requires an impractical number of live results
is a separate question. A wider native digit wins on this
calendar. Equal area and clock speed are not established.

## Giving the extra multipliers to the dense route

[Argument](../notes/core/a-common-digit-budget-and-independent-matrix-groups.pdf) ·
[Recorded input counts](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/3a8ef00683d66108be75db6d95aa2d42b97a2301/reports/statistics/2026-12-31-ordered-repair/README.md)

With 68 columns of digit arithmetic per tick, including the
four correction columns, the dense full-panel floor is
10,643,460 and 10,670,968 ticks. Grant it free preparation.
Alternating local buffers while retaining one write gives
upper bounds of 9,802,420 and 9,875,290 for the correction
path on TAESD and TAESDXL. The smaller margin covers 8.70
additional ticks per tap and tile on average.

This compares a fixed digit menu with the same width for the
whole operand. Independent channel groups can omit digit issues
separately. Their order and queue depth must be checked before
applying the result. Equal digit operations do not fix area,
frequency or other hardware costs.

## Which neighboring sites can replace controller memory

[Construction](../notes/core/the-queue-cost-of-intermittent-activation-visibility.pdf)

A three-tick correction is needed at every site or every third
site with unknown phase. At some positions the current window
also reveals an adjacent label. Seeing it every second position
allows a position table with three pending ticks. Two visible
positions then two blind need five, and three then three need
seven. A four-tick buffer distinguishes these arrangements even
though each gives the same number of observations. One bit of
history bypasses the visibility requirement on this family.
The access mask itself must be justified by the actual window
layout and ports.

## A local counter instead of a feedback wire

[Construction](../notes/core/the-cost-of-forgetting-previous-matrix-panels.pdf)

A common peak of 12 allows two site types to persist through
overlapping dyadic U4 windows. Selecting two low nonzeros in
one bank generates an exact two-tick repair while the other
site needs only a shifted product. A table restricted to the
current site cannot distinguish dense from sparse use. A visible
neighbor can change this conclusion.

For the [decoder rule](applications.md#a-narrow-matrix-path-with-column-corrections),
a deterministic service calendar makes a return signal optional.
Four local states reproduce the decisions for a four-tick limit.
Descriptors and terminal completion remain separate. This does
not measure the gain over all tables on natural images.

## One final write for the decoder

[Port proof](../notes/core/when-one-result-write-can-serve-two-compute-paths.pdf) ·
[Timing inputs](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/3a8ef00683d66108be75db6d95aa2d42b97a2301/reports/statistics/2026-12-31-ordered-repair/README.md)

With at most four pending correction ticks, use separate queues
for the matrix results and completed corrections. Five entries
per queue with one interface slot require 2,560 payload bytes
plus tags and state. One final write and an independent older-sum
read suffice under the given raster order. Charge a tick to
register the final adder and deduct the drain already counted.

| Charged ticks over ten images | TAESD | TAESDXL |
|---|---:|---:|
| Better fixed U2 route per tap and tile | 18,227,808 | 18,316,830 |
| Single-write local rule, upper bound | 15,529,557 | 15,602,309 |

Even with the comparator unchanged this leaves at least 14.80%
of its schedule as savings. Concurrent arithmetic and local
queues still matter. The bound proves neither a device speedup
nor a need for a second result-memory write.

## A narrow matrix path with column corrections

[Matched decoder schedules](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/3a8ef00683d66108be75db6d95aa2d42b97a2301/reports/statistics/2026-12-31-ordered-repair/README.md) ·
[Theory](results.md#the-value-of-foresight-when-a-matrix-product-can-be-repaired)

On the same W4 weights and U4 activations, keep the first two-bit
digit on the matrix path. Route the second to four column banks
if the pending work after admission is at most four ticks.
Otherwise issue it on the matrix path. A single shifted product
or a zero bypass takes precedence. All 83,230,720 integer sums and
all 20 decoder outputs match the direct computation.

The better fixed U2 route per tap and tile costs 18,227,808 and
18,316,830 ticks on TAESD and TAESDXL. Including setup, the local
rule takes 15,292,551 and 15,362,102 under the same service model.
Most of the difference from the unlimited optimum requires changing
resources. Exact foresight alone saves 1.31 and 1.30 ticks per
tap on average at the existing queue. Lifting its limit after
that saves a further 2.78 and 2.79. The predicted ceiling of two
ticks for the combined change fails on both.

These are modeled schedules for twenty convolutions per decoder,
not measured inference times. Native U4 uses fewer issues. Removing
all overlap makes the same decisions worse than matrix-only U2.
It is still necessary to distinguish a shared final write port
from serialized arithmetic.

## Pricing a vector correction at the join

[Argument](../notes/core/the-value-of-foresight-when-a-matrix-product-can-be-repaired.pdf)

A later matrix product can be replaced by a sum of selected columns.
When that sum needs two ticks after the first product, one following
single-tick panel hides too little work to save time. Two such panels
suffice. For a finite queue, solving in groups visible to the
controller costs at most one queue drain per imposed boundary.

This separates a reason to provision preview from a guarantee it
will pay on any particular graph. Count actual column banks, the
ability to deliver results and the next vector consumer before
claiming a gain.

## A bit saved by delaying a column

[Decision](../notes/core/when-a-quantizer-can-release-a-matrix-slot.pdf) ·
[Rank controls](https://github.com/Vokerlee/tensor-inference-experiments/blob/110bc537f7f997c5c034bc04ec9f4b8eb6e844ce/reports/statistics/2026-12-30-grouped-banks/README.md)

For two 128-byte panels sharing an attained 255, one additional
early bit suffices to release every unnecessary high slot. A
field encoder retains twelve bits and can require one column
correction. With ordinary immediate products two bits are
necessary, even if digit order can change. Four panels at one
scale need four bits even without the product restriction.

This is conditional on an exact injective projection. The tested
126-input groups illustrate a contrary decision. Their two spare
nibble positions in a 128-position transfer can hold the ordinary
flag if accessible. Paying for a correction or a wider link then
has no justification from this count. A released transfer still
needs an independent consumer to do useful work.

## Using a quantizer guarantee for early control

[Construction](../notes/core/how-a-quantizer-code-changes-the-value-of-an-early-flag.pdf)

An early consumer tests whether all high nibbles vanish. The late
sender can reread the high nibbles. It must help a second branch
recover all bytes. Two equal messages for 128 bytes require 512
retained bits with unrestricted inputs. Reserving byte 0x80 at one
known coordinate cuts the optimum to eight. Excluding it everywhere
reduces the unrestricted optimum to two, with no cheap decoder implied.

Two unsigned panels under one exact nonzero peak scale guarantee
a 255 somewhere. Local encoders still need 1024 bits in total.
A joint encoder needs only three, or 17 with simple fields. The
price includes seeing both panels together. Neither the early
availability of a matrix operand nor release of a late slot follows.

## One early flag can replace a refinement store

[First-reader law](results.md#how-a-first-matrix-reader-prices-the-rest-of-an-activation)

With 128 byte channels, equal four-bit stages and replay of the high
nibbles, a rank-one first row of ones forces 512 retained bits. One
nonzero coefficient forces four. A test of whether any high nibble
is nonzero also forces 512 on the full domain. Computing the flag
at the sender and appending one early bit permits sending low then
high nibbles without a refinement store. The replay itself, receiver
storage, test and actual packet size remain separate costs.

## Moving one bit to the first visit

[Quantized output proof](results.md#the-price-of-an-extra-late-code-for-quantized-outputs)

A clipped two-tap byte row with replay of the high nibbles and a
residual has all length-25 intervals as possible answer sets.
With four early bits, two retained states require 30 late symbols.
With 128 independent rows, two 512-bit messages require at least
153 retained bits. Changing delivery to 640 then 384 bits makes
128 retained bits sufficient. This comparison permits the early
message to be an arbitrary code. It need not feed an immediate
coarse computation.

## Who owns the high activation plane

[Map bound](results.md#state-bounds-from-one-shared-activation-map) ·
[Trained replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/4d85ecde59321246e1299576905f43da68da2602/reports/statistics/2026-12-31-spatial-carry/README.md)

With four early and twelve late bits per exact integer output, the first
MobileNetV2 reduction fits 196 KiB beyond an existing high plane, versus
over 301 KiB necessary without replay. Buying the high plane just for
this path costs 784 KiB including carries, against 350 KiB for a completed
product. All four reductions reverse. In thirteen stride-one controls
the raw low plane can go directly to a receiver with a dot unit.
All 2,301,824 integer results agree. This checks an operator interface,
not a network speedup or a requirement to keep that plane.

## When two carry values need three states

[Carry alignment](results.md#the-state-price-of-a-truncated-activation-across-a-matrix-join)

With a high-bit replay and an even late addition, the row (1,3)
gives carries {0,2} or {0,1} at the two possible low output bits.
No shifts make both sets coincide. The joint minimum across 128
independent rows is 203 bits, versus 128 with a free copy of the
low output and 256 with separate two-bit fields. Grouping five
ternary indices gives 206 bits before packet alignment. This does
not price an entire overlapping image or a clipped-only receiver.

## Which activation packet to reread

[Adaptive replay theorem](results.md#when-adaptive-replay-cannot-save-a-register)

For (a+y,b,c) with two early and one late digit, rereading a
removes the register. Rereading b or c leaves the same number
of unknown dimensions but still needs a register. A late mask
instead can force a full extra vector if addresses are fixed.
Homomorphic replay over modular integers can also waste the
benefit of a digit when the useful information lies in a high bit.

## When shared data remove or require memory

[Common activation theorem](results.md#the-exact-return-cost-of-a-shared-activation)

Two branches see (a,b) and (c,b) with one transmission each.
Returning (a+c,b) needs one retained digit even though the
private interval tests and output dimension fit without it.
Returning (a,b)+(c,−b) needs none, despite the apparent two-digit
first arrival. Both gaps scale with vector width. The shared input
must actually be readable by both branches.

## Trading private accesses for result traffic

[Placement law](results.md#when-a-bank-assignment-needs-the-next-update) ·
[Replay and controls](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/bc64237727f9ee4a17f05798957f7f5ca4de7c10/reports/statistics/2026-12-31-banked-inverse/README.md)

The [five-word inverse](#one-fewer-word-without-a-wider-update)
uses all three register pairs. Change placement on writeback to
serve them through two banks per parity. In the archived decoder
test all 8,388,608 bytes agree. At the same private peak the new
schedule reduces result writes from 32 to 20 MiB and storage from
704 to 544 KiB. Gated private traffic rises from 80 to 112 MiB.
With a common price per store type, moving data costs less only
above a result-to-private price ratio of 4/3. Modeled latency grows
by two ticks. The seven-word program fits a distinct capacity
regime. No energy or silicon timing follows.

## One fewer word without a wider update

[Port converse](results.md#why-a-register-port-can-change-the-order-of-a-matrix-inverse)

For free paired contributions in the square inverse, walking clockwise
takes six words at a private width of two and capacity of three.
Change the panel order to align two untouched directions and five
suffice, the same count as with full access. The decoder only adds and
subtracts. This is a fixed single-lane contract. Realizing all three
register pairs with two physical banks is a separate question.

## One idle panel without an extra register

[Registers](results.md#a-joint-minimum-for-return-traffic-and-retained-sums) · [Tested alternatives](applications.md#one-return-word-per-column)

The original partial inverse sends eight words per lane. Rewriting
two signed patterns lets an edge update both retained sums without
a transfer. Seven words suffice, or 28 MiB on the same shape. A
three-word state instead predicts five words and 20 MiB. The layer
replay tested the eight- and four-word programs. The new predictions
still require a check of private port widths and timing.

## One return word per column

[Port theorem](results.md#where-to-finish-a-spatial-inverse-at-a-given-port-width) · [Complete comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/076486b1c9c87125280dd73530173281ab83a0de/reports/statistics/2026-12-31-interval-return/README.md) · [Prior return](applications.md#two-registers-before-a-spatial-return)

On the same coded SD1.5 layer, partial and full inverses before a
256-byte return take 134851 and 134981 model ticks. Both reproduce
all 8388608 output bytes. The two private states are 64 and 128 KiB.
The corresponding result writes are 32 and 16 MiB. The smaller
private state therefore needs more total result memory. In both
schedules a single shared scratch access instead of two per tick
raises the dense update floor to 262144 ticks.

## Two registers before a spatial return

[Theorem and program](results.md#when-every-interval-bound-can-be-met-by-one-matrix-stream) · [Full-word service](results.md#a-cold-service-bound-for-a-shifted-column)

The paired square inverse can send one 16-bit residue per output
column and tick instead of the two product fields. Alternating
corner and edge panels allows one carry around four pixels.
The first two and last two panel spaces overlap. With 128 tiles
and 128 columns the retained minimum falls from 128 to 64 KiB
for independent pairs of residues modulo 65535. Actual shifted
products obey the construction but have a smaller alphabet.
The bound excludes register access, arithmetic and drain time.

## Sixty-one bits before a matrix product

[Width proof](results.md#how-many-early-bits-remove-a-matrix-direction) · [Independent positions](applications.md#one-choice-per-window)

For a loaded 128-square four-bit panel and centered two-bit input,
60 early bits require 26 packets of 256 bytes. One more bit permits
25 and 62 gives a simpler control. A sign plane uses 128 bits yet
needs all 32 packets. The same 128 bits for the first 64 full levels
give 17 packets. Count the source reads and partial dot products.
With all levels available, source execution can send one packet.
Reusing a panel at the consumer changes the comparison.

## One choice per window

[Proof](results.md#how-early-addresses-change-the-price-of-a-matrix-reduction) · [Arbitrary masks](applications.md#a-two-bit-return-before-the-last-eight-packets)

One of eight positions in each of sixteen windows supplies a vector
of 128 four-bit codes. With 32 early address bits, all operands need
eight 256-byte packets. Their exact sum needs six even with a simple
base and differences. The producer still reads eight packets in the
best banking case and does extra arithmetic. Returning all 48 bits
and computing the sum there takes just one payload packet.
Control timing and source service decide the choice.

## A two-bit return before the last eight packets

[Control threshold](results.md#how-early-mask-information-replaces-value-coding)

Send three high planes first. A router can use four local
fourth scores to identify one quarter with at most four
selected entries. Skip its low plane. Two bits arriving by
slot 24 permit 30 packets, below the unrestricted 31 without
feedback. A one-slot delay ties that floor. With two arbitrary
masks, the same control and affine records need all 32.

Waiting is a serious alternative. A producer with the full
mask by slot 26 and retained values can send four selected
packets by slot 30. Computing the sum there can do better.
The timing comparison excludes hidden storage and arithmetic
advantages on either side.

## One fewer packet before a late mask

[Packet proof](results.md#an-exact-packet-count-for-late-masked-products)

For 128 positions by 128 channels, every future mask selects
16 positions and permits error two in each sum. The exact
minimum for four-bit entries is 31 packets of 256 bytes.
All affine binary encoders need 32. Four groups of 31 low
bits, four remaining bits and a shared correction count
attain the lower bound. The same record serves any number of
these masks.

One unhidden slot of additional encoding or decoding already
removes the isolated service advantage. An exact sibling can
require the whole original tile. An early mask enables direct
gather. Neither follows from the late-mask contract.

## Why an optimal pair layout need not justify a pair unit

[Quantized graph law](results.md#when-reusing-a-rounded-pair-changes-the-answer)

On twelve ternary sites a matching gives radius six. Twelve
edges in four triangles give four. If the observations are
already available from a sibling, use the graph. To create a
new record solely for this purpose, each group of k sites can
instead retain k − 2 independent ternary codes and one sign.
That program reaches the same bound on every subset with
less work than producing the complete group. This rejects
a dedicated generator under the stated freedom.

## A transform can save reads without improving fidelity

[Integer source theorem](results.md#when-one-rounded-branch-can-replace-another)

At a common quantizer step, the one-dimensional Winograd input
transform helps a difference filter and hurts a sum filter.
At matched range-normalized width the spatial zero cell is
contained in the transformed zero cell. Therefore the
transformed view cannot improve the worst-case accuracy of
any linear target with arbitrary late residuals.

Two differences still require only two transformed fields
against four distinct spatial inputs at the specified tolerance.
For q contiguous requests with q at least two, im2col reuse
changes the spatial count to q + 2. A compiler retaining the
differences in advance also matches q. Do not equate this local
read advantage with a need for a specialized multiplier.

## Value words after routing

[Packet bounds](results.md#when-an-activation-packet-can-stay-unread) ·
[Trained scores](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/261407d63efca340a5503d18f6e680e3e9dbb0be/reports/statistics/2026-12-31-routed-value/README.md)

On the 384-pixel Birder BiFormer-S all 165888 low words have a
witness against their omission for exact results on independent
value inputs. At one code of tolerance, the bounds agree on the
optimum for 10366 of 10368 routes. A reverse scan saves 27.82%
of word reads against both words everywhere, or 21.55% against
the best fixed subset of ranks per block. With complete reuse
the first saving falls to 7.51%. Full values fit in 72 KiB.

Full network replay does not rank the methods consistently by
logit drift. All four FP32 probes have the same top class.
The score and value projections share a source. The operator
witness does not establish that an image can supply both.
Existing early gathering also precludes claiming a time saving.

## A shared port changes from activations to weights

[Order test](results.md#which-consumer-orders-need-coded-storage)

Suppose any three of four activation words can be due first. The
backing store supplies one of these, then switches to weights.
Three early cells cover two reads now and one later. Store two
singletons and the XOR of the other two words. If a member of
the pair is late, read its mate now and retain it. Otherwise
recover the pair now. No choice of three raw words works. If
that carry takes another full cell, four raw words fit instead.

With any two due first and two late, the same totals no longer
suffice with whole cells. Two independently addressable pieces
per word suffice with two parity equations over a suitable field.
The decoder and mapping remain costs. Giving software one final
deadline removes the reason to code.

## A deadline advantage can be small on average

[Simultaneous bound](results.md#a-port-decision-under-a-read-deadline)

At 18816 fast bytes, serving 16 of 49 three-word regions costs
32 versus 24 ticks in the unrestricted worst case. For any fixed
distribution some static placement needs less than 24.916 ticks
on average. For any list of 49 sets known before placement a
different guarantee is 27 ticks at worst. On cyclic intervals
an extra 128 bytes suffices to attain 24 with whole addresses.
These comparisons price the read interval. They do not include
the cost of learning a list or updating the placement.

## Fine scores do not always save value reads

[Read test](results.md#when-parity-cannot-hide-an-activation-bit) · [Service](applications.md#when-packing-keys-with-values-removes-the-gain)

Within the top-16 operator, choose scores preferring one token
position per row across all selected regions. Every change of
one region can then cross an output threshold by varying the
other regions. This preserves the 24 versus 32 tick guarantee
even for addresses selected after the scores, within the two
code classes. With equal token weights per region, retaining
a six-bit sum can suffice instead. A single schedule cannot
be judged by the volume of its materialized intermediates.

## When packing keys with values removes the gain

[Proof](results.md#when-routed-attention-needs-split-addresses) · [Source boundary](../literature/papers/2023-zhu-biformer.md)

On the 49-region, top-16 operator geometry, four-bit values alone
occupy three 256-byte words per region. At 18816 fast bytes a split
address and three parity banks achieve 24 service ticks against a
whole-word minimum of 32. Feeding both keys and values together at
four bits gives six words per region and removes this advantage.
A value-only read staged after routing and a shared gather are
different boundaries. The test does not assert trained reachability,
a particular accuracy or a whole-layer speedup.

## A pair graph selects the memory interface

[Port criterion](results.md#which-addresses-can-replace-activation-storage)

For every pair of eight independent 128-byte sites, one
backing read and one fast read per request cost 896 fast
bytes with coupled addresses. Splitting the backing and
using parity gives 768 bytes with four fast banks and 512
with eight. Replacing the split with one prearranged whole
address at 512 bytes requires 28 extra backing rows.
Bipartite requests gain nothing. This application requires
both sites to be observable and no spare read. It does not
prescribe an interface for a consumer using only a sum.

## A bit of control or a shifted accumulator

[Proof](results.md#when-one-mask-bit-replaces-a-column-shift) · [Mask semantics](../literature/papers/2017-uhrig-validity.md)

In a pointwise projection followed by a spatial reduction,
first ask when the validity mask arrives. If it is available,
sum the selected input codes before projection. If only one of
the two selection bits is available, project both remaining
sums. If neither bit is ready, the isolated-column example needs
at least 27 stored bits per issue at eight issues, even for
an arbitrary encoder. The record fits 27 bits by radix coding.
This is a conditional graph, not evidence that a specific
depth pipeline actually delays its mask.

## When a narrower return reverses the schedule choice

[Schedule](results.md#a-cold-service-bound-for-a-shifted-column) · [Ledger](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/2132a3c7caf28e83819ffea6aeda3c103c91432e/reports/statistics/2026-12-30-square-service/README.md)

With a 512-byte local result path the shifted square finishes
in 134715 ticks against 152570 for the earlier strip program.
At 384 bytes the unchanged square writes alone need at least
174763 ticks. The strip fits. A pair of rows and two latches
read each input word once. All 8388608 final bytes on one
designed image match direct correlation on the same codes.
Different scale partitions need not match. The counts assume
specified throughputs at one clock and exclude network quality.

## A single shift for trained Winograd returns

[Ten frozen weight banks](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/b55dee79fd2843de96ee0797bb7e3be91712ba48/reports/statistics/2026-12-30-square-return/README.md) ·
[General code](results.md#two-winograd-sums-in-one-word)

At activation peak six, none of the ten signed four-bit decoder
banks fits raw 16+16 for every input. **One constant shift of
15 bits works across all ten.** With the same order of the eight
pairs, maximum magnitudes are 59544 and 10248 for the first and
second sums. They fit signed 17 and 15 bits. Subtract the signed
low field before decoding the high part. Withdraw the general
encoder for this operating point.

At fifteen, no pairing of raw signed intervals works for any bank.
This rejects the predicted rescue by changing shifts. Five pass a
fixed odd residue rule and all pass an adaptive interval rule with
column-specific constants. The full-range code and all selected
plans match direct integer convolution on their controls. No model
quality or time comparison follows.

## A midpoint change instead of a second return port

[Full-range encoders](results.md#two-winograd-sums-in-one-word)

A four-site square uses eight issues of 256 byte products per output
column. No second register travels with the partial sum. The design
requires a prefix encoder, a word decoder, 192 bytes of packed mode
indices per 128-column bank, 16 transformed weight panels and a
modular inverse. These are implementation costs. A fixed filter may
need only shifts if its transformed sums fit smaller intervals.

The [earlier issue floor](#why-an-area-bound-can-still-be-insufficient)
assumed real linear routing of an ordinary sum. This code changes
the interface without widening its word. The difference in issue
count alone is not a measured latency advantage.

## Why an area bound can still be insufficient

[Linear penalty](results.md#a-linear-penalty-for-local-convolution-fields)

Even decoding the entire image together cannot spread just one
extra issue over arbitrarily many tiles. For 1024 by 1024 outputs
the mixed lower bound still guarantees only four extra issues
over the paired program. Do not select hardware from this
coefficient. Consider a different interface that changes how
many independent partial sums can traverse a return word.

## A footprint shared by strips and squares

[Retiling proof](results.md#a-convolution-connection-after-rectangular-retiling)

Let a scale decision see up to eighteen spatial vectors. For a
128-channel valid convolution the sixteen-site square is a legal
competitor to a four-output strip. It cannot replace access to two
coded windows at the strict deadline even with all output sums
decoded together. Raising the absolute error floor to four lets a
local implementation tie by reusing the overlapping rows. Pricing
the connection requires a quantitative margin and the delivery
costs. This comparison alone establishes neither time nor energy.

## A signed feedback choice for a projected context

[Width test](results.md#signed-feedback-and-the-precision-of-a-retained-record)

For any number of interacting sites, a negative candidate self-weight
and arbitrary neighboring signs at a specified total magnitude
allow six gate and five candidate bits at a normalized radius of
1/16. Flipping the self-weight preserves every absolute row sum
but rules out every positive scaled box even at zero record error.
This is a robustness property of two graph families. A failed
certificate does not imply failure on a trained trajectory.

The [stereo control](#recurrent-stereo-at-a-fixed-update-bound)
also changes sampled features via feedback. Its one-step bit
savings cannot be extrapolated to a task guarantee.

## Retention across repeated updates

[Horizon test](results.md#reusing-one-rounded-record-through-gated-updates)

With external gate inputs, select widths once for the largest
permitted shift in each logit. Compare the joint integral with
the state tolerance. The single-read exemption for a small second
error can fail. The [stereo graph](#recurrent-stereo-at-a-fixed-update-bound)
also changes the future inputs via feedback. Its final quality
cannot be certified from the reuse test alone.

## Recurrent stereo at a fixed update bound

[Six labeled scenes](https://github.com/Vokerlee/tensor-inference-experiments/blob/f537ea06a50d41b99047b790d892185f63118cd4/reports/statistics/2026-12-30-recurrent-stereo/README.md) test the
[joint update law](results.md#joint-precision-for-a-recurrent-stereo-update)
in the two-level RAFT-Stereo graph. Against separate gate bounds
the coupled rule saves 8.77% of the two encoded contexts and 2.94%
of all three including the FP32 reset. It meets the specified
1/24 bound at matched recurrent inputs. The chord upper bound
requires only 0.43% more total cache than the exact rule.

A static format chosen with hindsight within the same byte budget
has maximum matched error 0.15913 against 0.04163. It nevertheless
drifts less from FP32 on all six final disparity maps. Labeled
mean errors differ by only 0.000061 pixels. Reject the proposed
final quality advantage. The unprojected context is smaller still
if one pays for repeated convolution. No device speedup follows.

## Retained context for a stereo update

[Joint bound](results.md#joint-precision-for-a-recurrent-stereo-update) · [Model and code](../literature/papers/2021-lipson-raft-stereo.md) · [Delta control](../literature/papers/2022-rezk-shrink.md)

The reference implementation caches three context projections before
the disparity loop. The late convolutions determine which parts of
each projection remain important. At a hypothetical 16 bits per field
the three projections take 48 bits per channel and site. A qualified
eight-bit pair plus an unchanged reset takes 24. Retaining the source
instead takes only 16 but requires additional projections on reuse.
This calculation does not establish a deployed compression ratio,
a bound on disparity or a measured speedup.

## When three early bits replace thirty retained bits

[Final-output proof](results.md#the-memory-cost-of-moving-sensitivity)

A tile of 64 values in 0 through 15 uses a clipped residual with
one of seven shifts. At maximum error 0.5 each shift alone fits
256 bits. If the shift arrives after the tile, arbitrary joint
coding and fusion need exactly 286 bits. A three-bit message before
storage suffices for the narrower record. After a dense residual
mixing, at least 267 bits remain necessary without the early message.
This analytical example compares information at one cut, excluding
the cost of obtaining the condition.

## When a skip changes the value of a bit

[Joint error and proof](results.md#when-activation-errors-meet-again)

At fine and double steps, direct rounding gives radius one for either
sum or difference. Centred replay gives 1.5 for the sum and 0.5 for
the difference. The marginal branch bounds are identical. With four
U4 scales, preserving the direct worst bounds of all affine outputs
needs 29, 27, 23 or 16 record labels per independent scalar as alignment
grows from zero to three places. The lower bound allows joint coding.
It fixes branch grids. A compiler allowed to replace a final weighted
sum directly can bypass those grids.

## One binary choice per group

[Width and control proof](results.md#zero-preserving-replay-at-a-matrix-input) · [Receiver error](results.md#activation-replay-and-matrix-discrepancy)

For nine 64-lane U4 groups and four possible shifts, a row correction
can require the full 18 shift bits. An existing tag path can supply
them. A 64-output W4 panel with weights in −7 through 7 needs at most
5760 precomputed bits for the simple correction scheme. It preserves
a zero group. The alternative keeps four stored bits and uses one
binary choice per group between unit and half-unit operands. Each
zero lane survives. Alignment can require a fifth product input bit.
Joint coding would need only one bit above 2304 across the entire
panel on the half-step grid, without a cheap decoder guarantee.
These are different cuts. No hardware time or checkpoint claim follows.

## Tie control on a common reduction

[Proof](results.md#activation-replay-and-matrix-discrepancy) · [Measured distinction](applications.md#u4-scales-on-shared-decoder-lines)

For the mean of 64 independent activations at a factor of two, the
worst error in requested steps is 3/4 with ties to even. Alternating
directions by lane gives 1/2. Alternating only among tied lanes
gives 33/128 using prefix parity. For an identity receiver neither
rule improves 3/4. The useful freedom comes from balancing matrix
columns before the next operation, not from changing the storage
capacity. A general joint signing need not be cheap.

## Six positions ahead or one additional bit

[Graph derivation](results.md#the-reach-of-a-shared-activation-scale) · [Line evidence](applications.md#u4-scales-on-shared-decoder-lines)

In a stride-one convolution of width three, a five-bit matrix input
can align a four-bit activation by one position. For exponents zero
through four, a shared code needs six future sites to guarantee the
finest fully informed resolution. Two future sites can force a step
four times as large. With five stored bits each window can choose
its own finest compatible steps using only the two future sites.
This compares resolution and reach. It supplies no device timing
or trained output guarantee.

## U4 scales on shared decoder lines

[Two pretrained decoders](https://github.com/Vokerlee/tensor-inference-experiments/blob/f0efa825d42cea6cae938b487cd5fc908df0aa04/reports/statistics/2026-12-30-activation-plane-service/README.md) expose the cost of deciding which scale the matrix actually needs.
For the twenty rectified convolution inputs the [two layouts](results.md#storage-and-selective-reads-of-a-shared-activation)
both recover direct window rounding, even after three adjacent windows
share a read. Choosing one layout per layer instead of using the native
code with a flag throughout saves 0.20% and 0.24% of line bits including
writes and metadata. Keep the simpler hardware pending a physical price.

On all ten held-out inputs per checkpoint, direct U4 window rounding
is closer to the FP32 reconstruction than first rounding at each site.
Across images the mean squared differences fall by 26% and 23%.
Retaining each site's own scale without another rounding is closer
still in every case. Source image errors can reverse. The site variant
adds unlike steps inside one matrix sum. The experiment prices no such
alignment and measures neither throughput nor energy.

## Choosing a read layout for overlapping scales

[Proof and limits](results.md#storage-and-selective-reads-of-a-shared-activation) · [Earlier fine record](../notes/core/memory-across-unfinished-convolution-windows.pdf)

For signed four-bit requests the two minimum-store layouts have
read widths (4,5,5,5) and (5,4,3,2) by increasing shift. The first
wins when the number of unshifted requests exceeds the sum of shift
distances. The unsigned version adds a fourth shift. The rule prices
independent fixed bit planes and a known request per read. Sharing
one read across multiple requests or returning every bit regardless
of shift changes the comparison.

## One stencil and two memory organizations

[Placement argument](results.md#how-storage-pooling-changes-the-placement-of-matrix-work) · [Earlier window record](../notes/core/memory-across-unfinished-convolution-windows.pdf)

In a periodic 3 by 3 convolution, one band alternates high columns
and low neighbors while the other is uniformly low. Every individual
early decision increases storage from the all-late plan. In a shared
pool, opening a whole band beats both uniform plans for the specified
accumulator price. With permanently reserved four-bit fields the
all-late plan is strictly optimal. The costs refer to retained bits
at one barrier, assuming available scales and separate site records.
Timing, premature compression of results and joint operand coding
can change the comparison.

## Two bits after the maximum

[Argument](results.md#how-much-of-an-activation-scale-must-arrive-early) · [Earlier site record](../notes/core/memory-across-unfinished-convolution-windows.pdf)

For a four-bit symmetric quantizer with dyadic endpoints, one, two,
three and four tag values give optimal response counts 29, 19, 17
and 15. Two low exponent bits leave candidates a factor of sixteen
apart. On promotion all earlier codes become zero. One start index
avoids rewriting the buffer. This applies to one common scale. The
root of a maximum tree can send this tag downstream. Independently
variable subtrees still need the full exponent alphabet upstream.
Waiting, overlap and the quality of dyadic scaling are separate costs.

## A late activation peak at a trained convolution byte

[Column test](results.md#column-multiplicities-and-one-pass-activation-quantization) · [Frozen predictions and all pairs](https://github.com/Vokerlee/tensor-inference-experiments/blob/88641e2954301a1899874fc548e87c7de5b8259f/reports/statistics/2026-12-30-peak-columns/README.md)

On five SDXL and five SD 1.5 decoder banks, all 360 choices of
bank and last two spatial sites preserve every earlier column label
up to sign on the eligible rows. Each site supplies 128 binary16
entries. The patch peak sets the four-bit step before the trained
four-bit product. Even after a fixed byte bias, division by 128,
ties to even and signed byte clipping, 9896 state bits are necessary
against 9216 available at a byte per original entry. An advance
peak permits 2192 bits including exact row sums. This assumes one
read of each site in any fixed order and no other information.
An early peak has its own cost. The bound concerns a single patch,
not a sum over overlapping windows or the quality of a decoder.

## One byte before four-bit quantization

[Proof](results.md#column-multiplicities-and-one-pass-activation-quantization) · [Peak rule](../literature/papers/2022-dettmers-llm-int8.md)

Two balanced rank-eleven sign matrices have 1024 columns, identical
row histograms and the same eleven sign decisions as output format.
The input is binary16 and the peak sets a four-bit step by exact
ratio rounding. For one matrix, 8000 bits suffice with unrestricted
coding. For the other, at least 9472 bits are necessary even with
adaptive reads. If the peak arrives in advance, eleven 14-bit
accumulators plus the peak suffice in both cases. This separates
state budgets without assuming fast histogram coding.

## One contrast bit per plane

[Argument](results.md#a-bounded-replay-store-for-a-normalized-decision) · [Packed and pooled streams](https://github.com/Vokerlee/tensor-inference-experiments/blob/0cf400920ec55e75de1bec5e93d94ffd2431c9e7/reports/statistics/2026-12-30-range-replay/README.md)

A balanced signed spatial projection tests whether the contrast
exceeds half of one plus the centred absolute mass. Over 128 lanes
of 65,536 twelve-bit codes, a packed full scan reserves 12 MiB.
Dedicated first pages need 38 MiB. Pooling with inline links needs
8 MiB and adds 48 reads to the worst-case bound. Both decisions one
unit from equality force full band replay even after screening.
A coherent input avoids all post-stream reads. This is a receiver
design for that output alone, without measured task quality or
device timings.

## High-field placement and a replay budget

[Placement proof](results.md#how-partial-replay-replaces-state-at-a-normalized-gate)

A write path can choose its page from the coarse code. Once the
mean is known, counts and sums suffice on every page to one side.
Read the crossing pages and count the finest codes directly.
The construction charges up to one raw write per value and reserves
up to three times the raw vector. An immutable input requires a
separate placement or a separately priced index. The bit bound alone
does not determine whether this beats a second pass.

## When a gate allows a decision margin

[Proof and algorithm](results.md#how-a-decision-margin-prices-one-pass-normalization)

At a fixed positive margin, retaining every activation count is
no longer required as both length and range grow. A summary can
merge intervals without knowing the final mean. At small margins
a single bit still distinguishes independently varied groups of
activations. Compare actual counter widths with a raw copy or an
extra pass before using the design. The asymptotic upper bound
does not establish an eight-bit implementation advantage.

## One output bit at two thresholds

[Proof](results.md#one-output-bit-can-expose-a-hidden-normalization-histogram)

One balanced sign projection after absolute-deviation normalization,
1,024 eight-bit inputs, no rereads. Testing positivity needs only
an 18-bit signed sum. For the positive rounded code even 161 bits
do not suffice. The decision can be tested using integers only.
A different graph with a squared denominator uses 62 retained bits
for its comparison. Changing the operator or the threshold changes
the requested output. A second read removes the one-pass obstruction.

## One scalar or a broad normalized projection

[Width proof](results.md#storage-after-fusing-normalization-with-an-arbitrary-projection)

Take 1,024 eight-bit codes and any nonconstant integer row of
magnitude at most seven. A fused projection after conventional
normalization needs at most 66 bits between reads. After exact
mean absolute deviation normalization even 256 bits cannot
suffice. The mean and scale are hidden in both cases. If instead
the matrix is injective on the centred subspace, raw input storage
is optimal in order for either statistic. These are different
operators. No choice of a trained model follows from the widths.

## The price of replacing a square root

[Proof](results.md#the-storage-cost-of-a-centre-computed-by-the-graph) ·
[L1 layer normalization](../literature/papers/2020-lin-integer-transformer.md)

For 1,024 eight-bit codes, 44 bits suffice for the raw sum and
sum of squares. Even 238 bits do not suffice to compute the
exact sum of absolute deviations from the same mean in one pass.
A suffix can expose individual counts among 86 central codes.
This compares two different reductions. Retaining the input for a
second pass, reporting only a projection or rounding the denominator
can change the hardware implication.

## Ordinary bit assembly at the projection cut

[Proof](results.md#when-bit-packing-removes-a-matrix-port-advantage) ·
[Arithmetic control](#a-single-bias-changes-a-paired-port-budget)

For 64 three-bit inputs, the three panels all need 64, 48, 43 or
32 messages at widths three, four, five or at least six bits,
respectively. Concatenation at six bits removes the apparent reason
to specialize the mixer. Every message can use any two inputs.
The raw assembly needs access to a shared source for several
messages at narrower widths. Downstream matrix work, access and
port timing must be accounted for separately.

## A single bias changes a paired port budget

[Proof and construction](results.md#which-matrix-panels-can-be-compressed-before-a-rectified-sum)

In each group of two three-bit inputs a projection gives a value,
its reflection and a weighted sum. At a shared late ReLU threshold,
changing the reflection bias from seven to eight breaks an
endpoint exchange. Repeating the groups on 64 scalar inputs
changes the optimum from 32 to 43 paired returns with identical
signed weights. Each row may mix only two inputs with integer
coefficients of magnitude at most seven. A bit packer or a different
cut is outside the lower bound.

## Encoding before or after the return store

[Proof and construction](results.md#when-a-sum-of-rectifiers-requires-every-matrix-response)

For fifteen independent four-bit responses, a plain sum needs eight
bits. A shared late threshold before rectification raises this to
28 bits. Four late inputs with distinct supports for all fifteen
branches raise it to 60. A fixed affine encoder needs the full
60 bits in both rectified cases. With two terms per return and
coefficients of magnitude at most seven, ten byte returns suffice
and fewer cannot work. Placing a nonlinear encoder before storage
can exploit the common threshold. Actual encoding logic, input
access and visits remain separate costs.

## Trading return storage for a new site order

[Proof](results.md#pricing-recomputation-and-live-returns-in-a-shared-convolution) ·
[Trace and checker](https://github.com/Vokerlee/tensor-inference-experiments/blob/81bdfea807186750bf91f8cc3d43b57b95488645/reports/statistics/2026-12-30-dilation-return-store/README.md)

With three dilations 6, 12 and 18, a 72 by 72 map and resident input,
a raster sweep needs 438 return slots for the full saving of 3,600
issues. Two suffice with a free order. Retaining only one slot
sacrifices 72 savings but cuts intersite transfers from 2,016 to
1,656. Above a transfer price of one fifth of an issue, the latter
beats full pairing even with space to spare. All programs use
the same activation code per input site, unlike the window scales
in the [placement control](#finite-map-controls-for-a-shared-dilation-filter).
The replay checks exact integer outputs, not elapsed time or overall
memory with streaming input.

## Finite map controls for a shared dilation filter

[Placement theorem](results.md#when-a-whole-layer-beats-the-projection-grid) · [Predictions, integer outputs and correction](https://github.com/Vokerlee/tensor-inference-experiments/blob/07a9eb1bfe3f8780d43961a2a5617daf5592a050/reports/statistics/2026-12-30-shared-dilation/README.md)

With the branch geometry of [KSAC](../literature/papers/2019-huang-ksac.md)
and specified same padding, an independent augmenting-path assignment
confirms 90, 2,522, 456 and 3,600 pairs on 33 by 33, 65 by 65,
33 by 65 and 72 by 72. At 73 by 73 at least 49 requests cannot be
assigned to the first branch. The first checker overextended a
residue exclusion to side 72. Explicit output conflicts fix it.

On the synthetic 65 by 65 replay, centre pairing saved 1,270 issues,
and the fixed plan restricted to equal steps saved 1,570. Both
preserved every byte. A separate gain saved 2,522 but changed 165
of 12,675 bytes. This is a fixed layer geometry, with no measured
segmentation score or delivery cost.

## What a shared program on nine trained banks must keep

[Finite panel theorem](results.md#when-a-finite-filter-panel-forces-the-operand-code) · [Measured rank](https://github.com/Vokerlee/tensor-inference-experiments/blob/110bc537f7f997c5c034bc04ec9f4b8eb6e844ce/reports/statistics/2026-12-30-grouped-banks/README.md)

Any nine archived 128-output banks yield a square full-rank panel
on 1,152 input coefficients. If reused on the cyclic nine-position
projection graph, a common input program meeting the minimum-link
target must have at least 128 activation field uses with at least
25 values each. No assumption of linear weight encoding is needed.
The stronger test fails for a full square span. These ranks do not
establish a specific peak width on trained weights or place the
projection graph inside the original networks.

## Choosing the width of individual matrix slots

[Width theorem](results.md#the-activation-width-needed-to-benefit-from-shared-returns)

For seven positions, four-bit weight fields and two available
scales, reducing 56 issues to 54 on the 21-link cyclic topology
requires ceil(C/2) six-bit activation lanes. For 53 on the 35-link
topology the peak is C seven-bit lanes. The latter plan can use
five bits on 5C fields and seven on C more out of 106C reserved
slots. Duplicate an activation with opposite sign instead of
storing a five-bit weight difference.

This is free placement within a matrix issue. The lane count
cannot by itself justify a clock, port or energy claim.

## Pricing a running accumulator on seven-position projections

[Elimination and routing proof](results.md#when-one-accumulator-beats-every-disjoint-pairing)

At two available levels, 56 independent issues become 55, 54 or 53
with respectively 13, 21 or 35 permitted links. The corresponding
worst-case second writes are one, three and five. With additive cost
per extra write the threshold for moving beyond one pair is half a
matrix issue. This follows from the minimum write count at every
positive guarantee. A link denotes grouping permission, not a physical
wire. The calculation does not assume physical write overlap, trained
accuracy or a particular clock period.

## A path with two different pairing guarantees

[Graph theorem](results.md#shared-activations-and-the-links-needed-for-paired-projections)

Project all rows and columns of an odd m by m grid with tied weights.
At one scale a matching of m links attains the best saving of m issues.
At two available levels a spanning tree suffices to guarantee one.
With three or more, every one of the m² links is necessary to guarantee
even that one. Losing one link lets the highest row and column miss
each other. These are permissions to group work, without a physical
interconnect cost.

For m = 3 a five-link path forces eleven issues instead of twelve at
two levels. Keep that path and one shared vector per enabled pair,
but give each request its own remaining vectors. The private peaks
can alternate the labels, forcing twelve. Overlaps beyond enabled
edges matter. A running accumulator shared across groups is outside
this comparison.

## Supplying weights on raw reuse ticks

[Preload theorem](results.md#when-retaining-activations-can-hide-weight-delivery) ·
[Port and identity checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/f0acdef3b3802cf5f290075ebe751b823d287248/reports/statistics/2026-12-30-weight-arrivals/README.md)

At the [two-step worst case](#a-scale-dispatcher-that-ties-on-the-archived-image)
a 152,960-tick comparison replaces the older 163,840 fixed-program
bound. Three raw rows fit in the reserved ring. Retention alone
gives 153,386 model ticks. Splitting 214 of 2,304 words into a
second independent bank gives 152,958 without increasing capacity.
An immediate forwarding path gives 152,570. Addressing two halves
independently needs just 1,536 stored records and gives 152,618.
The original activations, matrix input sequence and final receiver
are unchanged. The design decision depends on the bank ports, cold
reserve and schedule. It does not certify device speed.

## A scale dispatcher that ties on the archived image

[Dispatch theorem](results.md#how-scale-tags-can-replace-activation-access) ·
[Input generator](https://github.com/Vokerlee/tensor-inference-experiments/blob/754ed5097c857606b67fb6e1651cacab01a03404/scripts/conditioned_image.py) ·
[Image schedule](https://github.com/Vokerlee/tensor-inference-experiments/blob/754ed5097c857606b67fb6e1651cacab01a03404/reports/statistics/2026-12-30-conditioned-image/README.md)

The marker at column 4j + 2 has a row-independent magnitude.
Consequently every vertical strip column has constant step.
Pairing adjacent rows costs 147,456 issues, the same count
as mixing horizontal requests. The synthetic pattern tests the
arithmetic and ports but cannot demonstrate an issue advantage
against dispatch. For vertical pairing up to distance two the
worst possible count under a floor below one is 159,232. At a
floor from two up to four it falls to 152,960. The cold mixed
schedule takes 154,874 model ticks. Only the former comparison
establishes a worst-case advantage from these bounds. Neither
establishes measured speed.

## A local compiler with different grids by row

[Ten-issue proof](results.md#the-exact-cost-of-a-local-convolution-strip) ·
[Coefficient certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/154e2117df55680a52c4da9c38de6ffda292e3a3/reports/statistics/2026-12-30-local-strip/README.md)

A single six-point grid would take twelve whole returns. Assign
the four non-endpoint positions of each row so that each belongs to
exactly two rows. At the endpoints an activation can reach 150 on
peak-six inputs. Replacing it by two products in the same issue
keeps both operands in range. This gives ten returns for the full
signed four-bit box and a signed 32-bit numerator at C = 128.
All 648 coefficients agree with direct convolution. Removing one
endpoint correction breaks one. The [paired schedule](#serving-two-strips-through-the-sink)
uses eighteen returns for two strips at peak six. Its timing does
not apply to the local program.

## A masked addition before a projection

[Channel criterion](results.md#when-a-channel-mask-costs-one-matrix-issue)

Add selected channels of row u to row v and project both by W.
For peak 63 a byte preaddition suffices. At peak 64, selecting
all channels still takes two issues because the addition can move
after the projection. Selecting just one of 256 requires three.
The selected and unselected partial sums of u have different readers,
even though there are exactly as many useful scalar products.
A split at the correct position supplies the two partial sums in one
issue. An equal split fits the balanced case. This comparison assumes
exact results and free operand placement.

## Trading activation error for access to a second window

[Threshold](results.md#when-activation-accuracy-forces-a-connection-before-multiplication) · [Decision](program/derivations/mixing-strip-requests.md) · [Timing under the strict policy](#dynamic-scales-on-a-dense-conditioned-image)

At an absolute floor of four intensity units in the raw code,
use step eight everywhere. Adjacent vertical strips then see the
same two middle rows. Both activation differences can be formed
within single windows. A value of four can become zero. Below
the boundary a scale controller with the whole image still cannot
meet the nine-issue target with local fields alone. The ability
to combine two input windows may already exist in software.
The theorem identifies access, without requiring a new unit.

## Specializing the program to trained weights

[Argument](results.md#how-many-trained-filters-can-replace-universal-tap-tests) ·
[Prediction and exact ranks](https://github.com/Vokerlee/tensor-inference-experiments/blob/110bc537f7f997c5c034bc04ec9f4b8eb6e844ce/reports/statistics/2026-12-30-grouped-banks/README.md) ·
[Service](#dynamic-scales-on-a-dense-conditioned-image)

All 1,280 cyclic groups of fourteen input channels in ten W4 banks
have rank 126. Any nine banks together attain rank 1,152. Thus the
local-field comparison survives specialization with partitioned
input access on each bank, or with all channels if the fields and
spatial decoder remain fixed across nine banks. Both boundaries are
sharp for this rank certificate. The weights were known, the graph
was designed and model quality was not measured.

## Dynamic scales on a dense conditioned image

[Quantizer criterion](results.md#when-overlapping-quantized-windows-act-as-independent-requests) ·
[Direct sum](results.md#when-output-sharing-cannot-replace-input-mixing) ·
[Port model](#serving-two-strips-through-the-sink) ·
[Changed stages and trace](https://github.com/Vokerlee/tensor-inference-experiments/blob/754ed5097c857606b67fb6e1651cacab01a03404/reports/statistics/2026-12-30-conditioned-image/README.md)

One 258 by 258 image supplies a 256 by 256 output of 128 channels.
The designed graph chooses a step per strip and restores it before
adding a late signed byte and rounding. Each pair takes 18 ticks
including repeated reads. The converter begins 36 ticks after the
first read and supplies two sites per tick after two pipeline
stages. The signed reader adds two more stages and emits eight
records in place of seventeen. With the original cold setup this
gives 18N + 7,418 ticks. At 8,192 pairs, 154,874 is below the
163,840 issues required by any fixed program with fields local
to one coded window and its scale across all inputs and filters.
The two 2 MiB stores use 2,039,808 and 1,853,952 bytes. The
64 MiB common store uses 17,498,752 bytes.

A 128-value converter serializing the same stream needs 294,912
ticks. This does not exclude forwarding or a different layout.
The trace is synthetic. [Dispatch](#a-scale-dispatcher-that-ties-on-the-archived-image) ties its matrix count.
The application demonstrates an architectural
decision under exact final code agreement. It does not show trained
quality, frequency, a need for a new chip or a measured speedup.

## A dense image and one late conditioning byte

[Proof](results.md#when-overlapping-quantized-windows-act-as-independent-requests) · [Earlier residual](results.md#identifying-overlapping-patches-through-final-residual-codes)

With activation steps 1, 2, 4 and 8, two signed ties recover all unit
filter responses from final clipped bytes. One signed conditioning
byte per channel at the reader suffices. For each strip of four
outputs a local-field program requires at least ten matrix issues on
average. A paired program uses nine even with differing scales.
Removing step eight leaves a shared threshold bit. Fixing the byte
at zero defeats the unit probes. Neither failure proves a cheaper
implementation.

## Which side of the matrix needs a connection

[Direct sum](results.md#when-output-sharing-cannot-replace-input-mixing) · [Finite schedule](#serving-two-strips-through-the-sink)

At 8,192 independent strip pairs a single decoder over the entire
batch still needs 163,840 issues if no activation field mixes
requests. The existing 154,843-tick construction mixes them before
multiplication. The comparison now includes all output routing and
cancellation with one linear direction per issue. It does not
prescribe an extra hardware unit if an existing vector path can
already form the differences.

## Serving two strips through the sink

[Construction](results.md#retaining-a-strip-advantage-through-the-last-output-bit) · [Paired replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/50c1cdd4e95ff21c236cc8e5ec0e758a5dfc0305/reports/statistics/2026-12-30-strip-service/README.md)

A cold schedule on 8,192 pairs takes 154,843 model ticks against
a lower bound of 163,840 issues for separate programs, including
ones that change their spatial transforms. A 32-bit result layout
would take 262,144 store ticks alone. The comparison uses exact
outputs and prearranged independent strips at peak six. It establishes
neither elapsed device time nor applicability to a dense convolution.

## Changing the decoder while keeping the weights

[Exact test](results.md#when-three-short-products-fit-the-resident-weights) · [Two strips](#two-requests-on-one-byte-interface)

At each interpolation point group the indices by the two panels
holding the weight row. Test sums and differences in wider arithmetic.
If two groups admit one polarity, the third takes pure terms.
Otherwise repeat one panel for four issues. The six-point scheme
therefore costs exactly 18 plus the number of failed points within
this pointwise class. Two points always pass at activation peak seven.
Spatially reassigning weight rows may save issues when the violations
are few but dispersed. This requires a separate data movement budget.

## Two requests on one byte interface

[Byte proof](results.md#when-two-requests-fit-a-byte-program-that-one-cannot) · [Why batching helps](program/derivations/mixing-strip-requests.md)

On two disjoint runs of four outputs of one convolution,
the shared program uses all 256 activation bytes per issue.
Its signed 32-bit numerator divides exactly by 24. The balanced
version needs seven independent transfers per output column.
At four-bit input peak seven, test the transformed differences
before narrowing. Identical strips pass and opposite extremizers
can fail. No input is requantized. Timing, acceptance frequency
and performance against retiling a dense image remain open.

## When extra products cannot be amortized

[Proof](results.md#extra-products-under-bounded-matrix-operands) · [Real control](#when-balancing-two-matrix-units-doubles-traffic)

With a universal three by three filter of peak seven and signed
weight bytes, a strip of 64 outputs costs at least 20.4 additional
products beyond 198 per channel on average, even with arbitrary
activation features. For four outputs and linear activation bytes
at peak 14, the excess exceeds 3N/512 slots for N strips. The latter
margin only excludes sublinear excess. Neither estimate establishes
a time advantage, or a lower bound for a single trained filter.

## Which strip costs survive byte operands

[Width proof and six-issue table](results.md#a-byte-limit-on-arithmetic-minima-across-batched-strips) · [Real control](#when-balancing-two-matrix-units-doubles-traffic)

With signed activation peak 14, a byte allows coefficient sum nine.
The real minimum of nine issues per four outputs fails even for
mixed batches. Two consecutive outputs still fit in six issues
instead of ten separate dense issues. The specified interpolation
uses peak 126 on activations and 98 on transformed weights for tap
peak seven. The exact inverse divides once by 24. Across 128 channels
its numerator fits a signed 32-bit accumulator. This compares issue
counts and gives no timing advantage without the transforms and links.

## When balancing two matrix units doubles traffic

[Proof and construction](results.md#the-exact-exchange-budget-at-minimum-matrix-work) · [Transfer bound](#when-two-spatial-readers-share-results)

For one strip of eight outputs, two independent groups of four
cost 18 ordinary issues in total. The joint minimum is 15. A split
of 14 and one attains four transfers. A split of eight and seven
requires eight. Two independent strips can balance at 15 issues
on each side and four transfers per strip. For seven strips a
balanced division at that traffic is impossible. For nine strips
it is attainable by moving seven endpoint issues. These results
concern exact real programs with arbitrary preprocessing. They
exclude finite operand ranges and link timing.

## When two spatial readers share results

[Subspace bound](results.md#the-cost-of-reconstructing-only-part-of-a-spatial-response) · [Earlier panel](applications.md#one-raster-through-the-last-scale)

Divide a 4 by 4 response into two 2 by 4 halves. For any assignment
of ordinary issues to the halves, count Q independent directions of
exchange after linear compression. Issue count I on N tiles satisfies
I + 27Q/16 ≥ 27N. This time the input transform is free. Reaching
the 330033-tick deadline at one issue per tick requires at least
1033 directions across the two sides. With a central inverse this
is a rank test on the routing matrix. It only prices physical traffic
if decoding is partitioned. The paired schedule also needs routing.

For one row of four outputs from a 3 by 3 filter, two adjacent pairs
take twelve ordinary issues separately. Sharing two results gives
nine issues by staggering interpolation points across the three tap
rows. One scalar cannot attain nine. This control uses real arithmetic.

## One raster through the last scale

[Proof and construction](results.md#sharing-raw-sites-across-locally-quantized-windows) · [Shared image replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/cb8de632a762d0ae3f4868653272e48c92a7a4b4/reports/statistics/2026-12-30-shared-image/README.md)

A 386 by 514 raster of 128-byte sites supplies 12,288 tiles.
The earlier [prearranged inputs](applications.md#retiled-spatial-service)
hide a misalignment. Interior columns touch three aligned pairs per
row, causing 30 reads in 26 ticks without reuse. Two alternating ring
halves, raw forwarding and a delayed four-site carry avoid the conflict.
Reading the skip 271 periods later separates the two expensive row starts.
The 256-lane converter has no spare ticks. The [inward paths](#two-inward-reductions-on-one-return-port)
and 128-byte output port then finish by tick 330033, including all
scale packets. The [seven-bank comparison](#when-clipping-preserves-the-overlap-bound)
requires at least 331776 ordinary pooled issues under the fixed input
forms. This narrow deadline margin is conditional on equal clock
rates and on the arithmetic contract. It measures no device or model quality.

## When a common scale is too coarse

[Minimax rule and proofs](results.md#when-accuracy-forces-a-loss-of-window-reuse) ·
[Overlap](#one-continuous-image-with-four-local-scales) · [Residual](#when-clipping-preserves-the-overlap-bound)

With scales 1, 2, 4 and 8 and D from 11 through 15, the least
worst error relative to a window peak is 1/(D+1). For four neighboring
outputs, the worst case requires all 36 products per input channel in
the one-filter model until the tolerance reaches 2/(D+2). Then a
three-scale program uses at most 32. For the separate matrix problem
with one scale per 4 by 4 block, below 1/D odd private anchors force
the final-code comparison on seven banks even if the selector sees
all raw inputs. A bound on absolute error of four instead permits
one common step eight. These are activation error guarantees, with
no downstream quality inference.

## When clipping preserves the overlap bound

[Argument](results.md#identifying-overlapping-patches-through-final-residual-codes) · [Stored row margins](https://github.com/Vokerlee/tensor-inference-experiments/blob/3b5236a5fab30b37be894c77588ebb4e847d44a8/reports/statistics/2026-12-27-tied-receiver/tied-receiver.json)

Both admitted SDXL banks 0.2 and 1.1 and all five SD 1.5 banks
pass for every bias in the given interval. SDXL 2.2 has insufficient
certified margins. The two peak-16 banks do not fit the byte panel.
The designed residual uses locally quantized codes on both paths,
including the skip. At the parity map, exact final codes imply
the same affine response. The ordinary bound is 27N issues for
integer arithmetic with pooled slots or ceil(163N/6) for the stated
modular arithmetic with two slots per channel. The paired program
takes 26N. No original decoder quality or timing is measured.

## One continuous image with four local scales

[Selector and dimension](results.md#how-local-quantization-changes-spatial-reuse) · [Pooled bound](results.md#shared-port-without-channel-quotas)

Adjacent 4 by 4 output tiles read overlapping 6 by 6 patches of one
integer image. The smallest admissible peak scale can alternate
between 1, 2, 4 and 8 by the two coordinate parities. For peaks 11
through 15 this exposes all logical patch coordinates to affine tests.
Thus the 27N ordinary issue bound on the same panel and the 26N
construction apply before rounding under the stated rank and range
conditions. A uniform scale gives the much smaller physical dimension.
The argument does not price the selector or establish how often such
maps occur.

## Two inward reductions on one return port

[Design](results.md#choosing-the-matrix-cut-from-the-readers) · [Hosted control and exact checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/4278aadb2504e419f9f89ec5d66c4435e66cf3cb/reports/statistics/2026-12-30-inward-reductions/README.md) ·
[Original schedule](#retiled-spatial-service)

Two 128-row reductions meet in a common column stage. Select one sum
with two binary gains or two spatial residues. At one cell per tick,
128 reduction ticks, 127 horizontal ticks and two endpoint ticks give
the required 257. One 256-row chain needs 383 before its endpoint.
With two contexts both write margins reach one tick. Removing the
weight skew overwrites an active coefficient. The checker reproduces
the parent trace and separately exercises four panels with exact dots
and folds. The independent staged finish is unchanged. This design
needs matching partials at the center and separate coefficient links.
No serial impossibility, actual clock or network-level gain transfers.

## When an extra stage costs more than a bit

[Width and recoding proof](results.md#when-recoding-cannot-replace-the-last-bit) · [Single boundary](applications.md#one-matrix-boundary-for-two-readers)

Choose a different pairing with small products second. For the mixed
panel, one bit and eight internal recoders suffice. Zero bits fail
even after every product under the unchanged addition rule. Reducing
the tag from two bits to one saves 2048 bytes on a 128 by 128 suffix.
If each recoder inserts one stage carrying 33 bits per column, its
eight stages add 4224 bytes. Folding into the existing logic or
providing a separate path changes the cost. The segment count is
optimal for the independent interval envelope only.

## One matrix boundary for two readers

[Width proof](results.md#two-spatial-residues-through-one-ordinary-adder) · [Scale mode](results.md#a-scale-change-inside-an-integer-accumulator) · [Convolution](../notes/core/choosing-the-second-convolution-transform-after-the-first.pdf)

At a 128-product boundary a 32-bit path can recode the first partial
and continue ordinary additions. Binary gains need no side data.
For two spatial residues, use 14 matched pairs of large forms and
12 pairs ending in a small form. Two data bits per column and row
in flight cost 4096 bytes over a 128 by 128 suffix at full occupancy.
Unrestricted ordering can require 6144 bytes. Both return 512 bytes
per issue. This worst-case width is for a uniform column interface
with no intercolumn code and no recoding during the suffix. A
different adder, extra access to earlier responses or independent
half-array outputs changes the comparison.

## Four output tiles with independent visit orders

[Argument](results.md#when-output-tiles-can-share-a-scale-obstruction) · [Integer certificates and failed checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/8c9ae51ac28ab6e125322d38dadafe712497f646/reports/statistics/2026-12-30-tile-bounds/README.md)

On the two stored value projections, allow panel changes individually
on 128, 128, 128 and 64 output rows. The full-matrix bounds on total
programs are 10 and 11. One triple passes the new sufficient check in
block 0 and all four triples in block 1. This leaves 10 and raises
11 to 12 under common input preparation, against eight visits with
an internal scale change. These are lower bounds for the ordinary
schedule. No single tile passed, so independent inputs per tile
leave only the baseline eight. The test uses observed masks with
exactness required on the full byte domain for each mask.

## When more storage separates two programs

[Visit law](results.md#from-scale-configurations-to-panel-visits) ·
[Mask sets](applications.md#seven-configurations-and-six-matrices)

One pending vector forces frequent changes even with internal shifts.
When all unfinished answers fit, a pair of fixed panels needs two
visits. For the second trained mask set, the ordinary program needs
six in the two-bank model and at least five in a shared pool. The
disjoint bank minimum is attained. At four output tiles per visit
the banked comparison saves 16 tile setups with equal issue counts.
This is meaningful only if the exposed setup cost exceeds the added
split cost in aggregate.

The pooled window uses the same eight probes and a mask-dependent
order. It fits the two 2 MiB stores by capacity. Interleaving output
tiles and independent selection of coefficient slices could change
the comparison.

## Seven configurations and six matrices

[Family proof](results.md#how-many-weight-configurations-serve-changing-activation-groups) ·
[Measured mask sets](applications.md#four-moving-groups-in-a-value-projection)

For four groups of 112 inputs and a 256-byte port, any joint library
covering every binary mask in two chunks needs seven configurations.
Each configuration is a pair of matrices. Two independently addressable
banks need six matrices in total. The three relative patterns in each
half attain this minimum with a fixed grouping.

Retrospectively the two trained mask sets need four and seven joint
configurations respectively if every code allowed by each mask must
be handled. This prices alternatives before execution. Generating
coefficients during loading, sharing parts of a matrix and changing
the activation grid require different comparisons.

## One integer word or another resident panel

[Derivation and service model](results.md#a-scale-change-inside-an-integer-accumulator) ·
[Trained contract](applications.md#four-moving-groups-in-a-value-projection)

One 20-bit word is sufficient for a 112 plus 112 reduction with four-bit
weights and either of two shifts per half. A realizable row rules out
19 bits without side state. The proposed boundary transformation can
therefore implement two split chunks without a second partial register.

The competing ordinary program can group tokens by the relative scale
of each pair of input groups. Six coefficient variants across the two
chunks need at most 786,432 padded weight bytes for 448 outputs and tie
the eight matrix issues per token. This fits the proposed 2 MiB operand
store. An advantage over such a program requires costly panel changes,
routing or buffering. A wider internal return with local merging can
also change the comparison. The clock and final quality remain open.

## Sixteen low bits or eight channels

[Optimal relaxation](results.md#the-price-of-relaxing-a-tiled-projection) ·
[Why the reference matters](applications.md#four-moving-groups-in-a-value-projection)

For the two modes with 336 unchanged and 112 changing channels, two
256-byte chunks fall short by 16 positions under exact execution.
Coarsen 16 of the first group in the second mode, or drop eight of
them entirely. Either count is minimal in its class. The folded
coefficients can require more bits. These are alternatives for the
specified pair of modes, without a claim that one such placement
serves all four-quarter masks.

A four-input construction gives a strict gain from a scale boundary
with unchanged weights. Under a different reference the coarser choice
already minimizes the loss without any placement constraint. The extra
boundary then buys nothing. Check this ordinary program before valuing
an exact implementation of a fixed grid.

## Four moving groups in a value projection

[Report and frozen predictions](https://github.com/Vokerlee/tensor-inference-experiments/blob/b5512a830e0de49cf26a0a035566a7cb23fcf38f/reports/statistics/2026-12-30-scale-tiling/README.md) ·
[Tiling law](results.md#the-exact-tiling-cost-of-two-changing-activation-scales)

The two trained TinyViT value matrices have 448 independent columns.
A token chooses between two steps separated by a factor of two for
each of four 112-channel groups. Each of 16 windows contains a pair
of masks differing on one group. Absorb the unchanged factors into the
columns. The lower bound excludes two ordinary 256-byte chunks for a
stationary program serving the full domain of those masks. It does not
exclude a lookup specialized to the observed inputs.

Three ordinary chunks suffice for all masks. Let a, b, c, d be the
four gains in {1, 2}. The first two chunks scale by a/2 and b/2 and
double their own weight columns. The third uses c unchanged. For
each fourth-group code q, place u and v in the first two chunks with
weight multipliers 1 and 3. Require a u + 3 b v = 2 d q. All 4,080
scalar cases passed using signed bytes. This uses 560 positions and
can widen the four-bit weights. Two chunks with a shift inside each
use 448 positions. The counts correspond to 12 and 8 matrix issues at
128 output lanes, before charging the new scale path.

Independent ordinary steps per pair of quarters change the answer.
At fixed integer weights the shifted grouping increases squared logit
error by 46.6% in the first block and decreases it by 20.6% in the
second against the best pairing. Against original floating logits the
best ordinary pairing wins in both. The cross term with the weight
error explains the second reversal. Reject a general quality argument
for the split here. The inputs have no task labels and the counts
are not execution times.

## When two reduction chunks stop fitting

[Tiling law](results.md#the-exact-tiling-cost-of-two-changing-activation-scales)

For 448 full-rank inputs in two 256-byte chunks, consider a change of
one group by a factor of two at signed eight-bit radius 127. Two
chunks fail precisely when the smaller group has 65 to 127 members.
Rare changes permit copies and balanced groups permit separation.
At a split of 336 and 112, widening each chunk to 262, allowing
a scale boundary inside a chunk or adding a third chunk all restore
feasibility. A smaller code radius can also remove the obstruction
by absorbing a power of two, at a possible quality cost.

These are predictions for an exact arithmetic model. Test the group
patterns and downstream error before choosing a device change.
An ordinary per-chunk quantizer may beat a more finely grouped
shift-only design on quality even when it cannot reproduce its codes.

## Exchange the streams before the product

[Support bound](results.md#the-price-of-mixing-stationary-matrix-results)

Two 64-channel streams feed an addition and a projection of their
difference. With one sum per answer, stationary byte coefficients and
128 input slots, changing the relative scale by eight forces every
slot to change stream. Exchanging the halves, doubling one stream and
negating the lower answers suffices. Fixing the assignments instead
requires exactly 64 additional input slots. Both alternatives fit a
256-byte input if the corresponding weight columns are available.

Check addressing and a direct vector path before costing new hardware.
The fixed-slot decoder bound assumes neither can supply a second source.

## One signed addition per shared coordinate

[Derivation](results.md#stationary-matrix-weights-under-live-activation-scales) ·
[One input stream](#one-stream-for-the-rgb-columns)

Two 64-output panels request different encodings of their 64 common
inputs. Both work separately. The fixed 256-input, 128-output byte
operation cannot serve the pair with only scalar recoding, even when
allowed to permute the inputs and mix the output rows. Supplying a
shifted copy at the fan-out works. A competing vector program adds or
subtracts the common input in the adjacent group and needs 64 binary
lanes. The fixed-wiring bound proves this connection count is minimal.

This construction needs range for the extra sum, matching column
directions and a route to the second vector. Two resident panels and
multiple issues are further alternatives. Neither the matrix count nor
the width test prices the service time of the affine decoder.

## One stream for the RGB columns

[Broadcast proof](results.md#the-number-of-answers-on-a-broadcast-matrix-port) ·
[Original independent test](#the-independent-rgb-test) · [Same counts](https://github.com/Vokerlee/tensor-inference-experiments/blob/824dbc3249fd681231190f24547bdc40478e4ebc/reports/statistics/2026-12-30-rgb-returns/README.md)

Keeping the recorded projection, public peaks and answer count, require
one shared byte stream and weights fixed for those peaks. Three returned
integers require at least eight 256-byte feeds. Six returned integers
fit in five feeds with repacking or six on packet boundaries. The latter
program uses more column products and transformed weights. This compares
feeds with available output columns. It does not impose the independent
test's total product budget on the six-result alternative.

This is a deduction under an extra physical restriction, not a successful
prediction for independent inputs. There is no latency claim. Even the
three-result approximation with already measured envelope bounds may
make the exact contract unnecessary.

## The independent RGB test

[Frozen test and report](https://github.com/Vokerlee/tensor-inference-experiments/blob/824dbc3249fd681231190f24547bdc40478e4ebc/reports/statistics/2026-12-30-rgb-returns/README.md) ·
[Counting argument](results.md#joint-returns-for-independently-scaled-matrix-inputs)

The independent-output prediction failed on the trained SDXL decoder.
Use one interior convolution window and the stored order of the three
four-bit rows. Modular witnesses exist in groups 0, 2, 4 and 6.
Among the remaining 760 free columns, only 370 are nonzero.
Counting 5,992,377 independent triples gives a joint answer lower
bound reaching 56.5% of the independent capacity bound. That does
not settle whether three byte dot results suffice under an average
budget of 1536 products per result.

Six results with one shared input are sufficient. Three suffice when
rounding the peaks to multiples of 144. The resulting deviation stays
below 0.011% of the row envelope, which can greatly exceed the actual
output. No generated image, latency or task score is involved. Whether
the three results must use the same input is a separate premise.

## Sharing a return across three outputs

[Exact comparison](results.md#joint-returns-for-independently-scaled-matrix-inputs) ·
[Two peaks](#one-peak-or-two)

Three dense rows over two independently scaled halves can be evaluated
using a 195-byte vector and four columns. This replaces six separate sums
by trading sparse transformed weights, digit extraction and small linear
combinations for two fewer results. A decoder observing three sums cannot
recover the exact outputs on the constructed family, even if it shares
all three. A wide array may issue all six sums at once. There is no
latency claim. For close peaks a common scale can suffice under a
slightly different output contract.

## One peak or two

[Derivation and controls](results.md#trading-scale-bits-for-one-pass-activation-storage) ·
[Late peak](#late-peak-or-replay)

Two halves of 32 triples each can be encoded in 45 bytes per half. If the
graph permits that partition without separating any row, two independent
scales need no extra row result. A dense signed four-bit weight row reading
both halves admits inputs that need two results at a four-bit activation
interface. The single-scale 13-level packet always uses one for that row.
The alternatives meet a common error bound and need not agree pointwise.
Charge the permutation, radix conversion, extra reductions and any replay
before choosing a device. No measured latency follows from the count.

## Late peak or replay

[Proof](results.md#when-a-late-peak-forces-activation-storage) ·
[Early peak](#choosing-a-range-before-writing-the-skip)

For 64 signed 16-bit detail triples, at least 2701 of the first 2880 bits
must survive after 60 sites if every input must satisfy the tight bound
in the fixed-list model. The packet can end in just 704 payload bits and
a 15-bit peak. An upstream peak or a second read changes the comparison.
A relative allowance of 1/32 permits ten bits per scalar plus a running peak,
with updates on exponent changes. The port cost of those updates is separate.

## Choosing a range before writing the skip

[Derivation](results.md#adaptive-range-selection-for-a-fixed-activation-packet) ·
[Fixed layout](#eliminating-the-detail-inverse-table)

With known peak M, one triple (M, 0, 0) can keep the smaller scale,
while (M, M, 0) forces a fallback for the proposed rule. An AND across
64 local tests chooses which labels to release. Store 13 bits per early
triple plus a running bit, or replay the producer. With exact scales,
maximum absolute error falls from M/12 to M/16 on passing groups and is
unchanged on the rest. The extra live storage competes with the producer,
even though the final packet stays at 90 bytes. This is a proposed mode,
with neither a measured admission rate nor a network quality result.

## Eliminating the detail inverse table

[Direct fields](results.md#a-filter-test-for-direct-magnitude-bit-packing) ·
[Original storage comparison](#when-a-generator-stack-fits)

For a four-bit midpoint label keep the sign and two low magnitude
bits. A two-bit position restores the three missing flags. This
eliminates the optional 4 KiB inverse table that would have defeated
the four-row fit with 512 bytes spare. With independent rows the
direct pair still attains the 7,880-unit minimum. The internal
assignment uses short fields rather than the earlier enumeration.
The original hosted test covers the outer pair tags, while the
new inner fields have a constructive proof.

The input (1, −1, −1, −1) reaches all three half-scale thresholds.
Outward ties break the position rule. Finite arithmetic needs its
own admissibility check. Neither the placement proof nor the direct
inverse establishes a throughput gain.

## When relative comparisons cost more

[Packet and proof](results.md#relative-score-precision-at-equal-linear-rank)

The tolerance for each requested log ratio is the same in
both columns. Each field must answer a query chosen after encoding.

| Number of bounded logits | Precision parameter p | Reference bits | All-pair bits |
|---|---:|---:|---:|
| 8 | 4 | 25 | 29 |
| 64 | 8 | 448 | 505 |

The all-pair task permits the same hidden shift but demands
consistent accuracy on more differences. Four records of 64
logits fit in one 256-byte unit either way. The extra bits
alone do not establish another transfer.

## Identical triples, different packets

[Width proof and explicit matrices](results.md#packet-width-from-the-joint-range-of-linear-readers)

Take four linear outputs of twenty independent real inputs.
The two matrices have identical entry magnitudes and identical
row Gram matrices. Every three-row restriction agrees up to a
permutation of the input coordinates. Their four-output ranges
occupy different fractions of the normalized cube.

| Sign columns before four private inputs | Volume fraction | Minimum bits at eight-bit tolerances |
|---|---:|---:|
| Even parity twice | 9,025 / 83,521 | 29 |
| Every sign pattern once | 12,609 / 83,521 | 30 |

For 70 independent blocks, 70 fields of 29 bits fit in 256 bytes.
For the second matrix the product volume excludes even arbitrary
joint packing within those bytes. The field count does not bound
the time or memory needed to rank the cells.

## When a generator stack fits

[Alignment proof](results.md#when-local-pairs-attain-the-aligned-storage-minimum) ·
[Frozen prediction, checked code and full layout table](https://github.com/Vokerlee/tensor-inference-experiments/blob/5e7e2cbd435b832d433adfbfb9c489cfcb7b9d13/reports/statistics/2026-12-30-wavediff-storage/README.md) ·
[Source contract](#saving-detail-planes-for-a-later-convolution)

Two WaveDiff image settings share a 256-wide internal grid and
1,490,944 simultaneously live detail triples per sample. The comparison
charges one scale of 16 bits per 64 triples. Each alternative delivers
the same proposed four-bit midpoint labels. The allocation below has
8,192 units of 256 bytes. The inverse table is outside it.

| Representation | Strip height | Units stored | Units read on fresh row starts |
|---|---:|---:|---:|
| Three fields | 1 | 8,984 | 8,984 |
| One rank | 1 | 8,256 | 8,256 |
| One rank | 2 | 8,196 | 8,256 |
| One rank | 4 | 8,190 | 8,256 |
| Two ranks per code | 1 | 7,880 | 7,880 |

The first two smaller internal grids fit even with three fields.
At side 256 pairing meets the row-aligned minimum, including against
full radix packing. The hosted check tested every supported pair.
The subsequent proof prices two alternatives. With single ranks
and no pairing, a maximum strip height below four cannot suffice.
With independently aligned rows, exactly 53,248 pair operations
suffice and are necessary if each row may use a prefix of pairs.
A shared 4 KiB table inside the allocation raises this to 69,632
and eliminates the single-rank fit.

The 2 MiB reservation is a design variable inside a larger pool.
Even ordinary BF16 skips plus plain detail fields fit alone in
64 MiB. No external spill or speedup follows. The comparison
checks layout and label recovery, without running a checkpoint.

## Saving detail planes for a later convolution

[Width proof](results.md#minimum-record-widths-for-a-haar-detail-skip) ·
[WaveDiff source path](../literature/papers/2023-phung-wavediff.md)

In the frequency-aware generator block the low band proceeds through
the network. The three stored detail bands later enter a grouped
convolution, one band per output row. Their filters may differ.
The following comparison assumes four real samples bounded by one,
a shared known scale and unnormalized details. Each packing preserves
its own reference labels. The error column is the maximum absolute
error in one detail.

| Four-bit scalar convention | Error | Distinct triples | Bits for the exact labels |
|---|---:|---:|---:|
| Midpoint with inward ties | 1/4 | 1,232 | 11 |
| Signed with zero and inward ties | 2/7 | 847 | 10 |
| Signed with zero and even ties | 2/7 | 1,035 | 11 |

All three plain layouts use 12 bits. At scaled values (3.5, 3.5, 3.5)
the signed choices return three threes or three fours. The latter
triple cannot occur with inward ties. Replacing a tie rule would
change the integer program. The code counts apply to the real box
with exact arithmetic. Neither training accuracy nor the common
row-mixture condition was tested on a checkpoint.

## Paying for the grid choice

[Joint rounding proof](results.md#choosing-a-shared-grid-before-activation-rounding)

Take 256 orthogonal sign columns with uniform row prices. For 196
vectors, pack all records consecutively and round up only at the
end. The common unit is 256 bytes.

| Input interface | Bits per vector | Payload units |
|---|---:|---:|
| Independent labels | 1,024 | 98 |
| Intervals with optional exact signed sums | at least 929 | at least 89 |
| Two grids on each group of eight | 864 | 83 |

These counts compare the same per-row worst errors. Padding each
vector to a whole unit erases the difference between the first and
last formats. A four-bit multiplier can consume the main digits
after unpacking, but then needs an offset proportional to the
group weight sum and the transmitted phase sign. With general
weights that correction can be dense. Reading just one channel
of an eight-channel group already doubles the permitted error.
This is a constructed comparison, without a timing claim.

## Can group sums replace one activation bit?

[Group statistic bounds](results.md#what-group-statistics-can-recover-after-activation-quantization) ·
[Derivation](../notes/core/what-group-statistics-can-recover-after-activation-quantization.pdf)

Changing 256 uniform prefixes from four to three bits frees 256 bits.
For a centered byte input scaled to its peak, at least 56 groups
of exact sums require more than this side field. Thus at most 54
channels can be singletons in a fitting partition. Test the prices
of the other 202 channels against the four-bit row budgets.

For a 256 by 256 orthogonal sign matrix, preserving all four-bit
midpoint bounds requires at least 69 groups even with full residual
histograms. With identical columns one sum suffices. The obstruction
concerns exact sums under the side budget. It does not exclude
overlapping measurements, lossy messages with more groups, or
statistics that retain the locations of large errors.

## Pricing the six QKV records

The [integer witnesses and original prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/4fd3e17689177ea40e592e61ed0662535f1f33e6/reports/statistics/2026-12-30-group-residual/README.md) use the same
weights as [the independent-channel comparison](#six-trained-projections).
Here all 256 fine codes come from a centered, peak-scaled vector.
A fixed partition supplies one exact residual sum per group after
retaining three bits per channel. Each row must still meet its
four-bit midpoint bound on all admissible vectors.

| Lower bound per position | Block 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Singleton channels required | 51 | 60 | 63 | 62 | 64 | 65 |
| Side bits, zero total only | 238 | 283 | 298 | 293 | 303 | 308 |
| Side bits, varying rounded total | 263 | 308 | 323 | 318 | 328 | 333 |

The preregistered test sought at least 55 singletons in each block.
It settles five. The proof added after seeing block 0 uses the
fact that centering the real input does not determine the rounded
total. At fixed prefixes, each choice of 32 residuals per required
singleton coexists with 253 possible totals. The sums identify
both, so even 51 singletons require 263 side bits. The 256-bit
budget fails in every block without a new measurement. The
55-singleton prediction remains open for block 0.

This is a storage exclusion for that interface. It does not show
that a running network visits the witness inputs. Moving the joint
decision ahead of rounding changes the encoder and falls outside
the exclusion.

## One sum before the matrix

[Minimax bound](results.md#the-price-of-rounding-a-centered-activation) ·
[Construction](../notes/core/the-price-of-rounding-a-centered-activation.pdf) ·
[Real-arithmetic comparison](../literature/papers/2024-ashkboos-slicegpt.md)

Take a 256 by 256 matrix of ones with diagonal entries changed to
minus one. Produce another by reversing every other column's sign.
All entry magnitudes and singular values agree. The preceding
vector operation centers, scales by the current peak and rounds
to 256 odd levels between −255 and 255. Each matrix must match its
own best maximum row error from four-bit prefixes with no fine sum.

| Maximum error in doubled code units | Original | Reversed columns |
|---|---:|---:|
| Four-bit midpoints | 3,840 | 3,840 |
| Best four-bit decoder without sum | 284 | 3,840 |
| Best three-bit decoder without sum | 316 | 7,936 |
| Best three-bit decoder with sum | 62 | 7,874 |

A one-bit prefix per channel and an eight-bit fine sum suffice for
the first matrix, with error at most 254. For the second, even
three bits and that sum fail. The distinction concerns one specific
statistic. A separately priced signed sum could expose the second
matrix's common term. The construction proves a difference in
required information, without a speed claim. Both matrices have
cheap factorizations.

This test uses a particular order of normalization, scaling and
rounding. The [six trained projections](#six-trained-projections)
used full byte inputs. The result transfers ordinary midpoint
bounds to the stated centered domain only. It does not show
that a checkpoint implements this order of operations.

## Choosing precision before profiling

[Row mixture bounds](results.md#when-a-mixture-of-output-rows-rules-out-bit-savings) ·
[Calculation](../notes/core/when-a-mixture-of-output-rows-rules-out-bit-savings.pdf)

Match each output's worst absolute error under a four-bit midpoint
code on byte inputs. Consider four rows, two copies each of
(8,4,3,1) and (8,4,1,3). Widths (5,4,3,3) save one of 16 bits,
attaining the bound. Replacing the rows by the four cyclic shifts
of (8,4,3,1) preserves every row histogram but excludes any saving
under independent coding. The channel receiving a large coefficient
matters across rows.

For a single row (2,1) applied at 32 positions, binary interval
widths cannot improve on 256 bits. With independent channel records
the exact minimum falls to 254 bits if arbitrary interval lengths
are packed across positions. The continuous price is about 250.56.
All three costs preserve the same row bound. None prices the work
of a nonbinary decoder or the padding of a physical transfer.

### Six trained projections

[Prediction, certificates and replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/1a5ead47152f90e64d756556d02c3ec5641918f0/reports/statistics/2026-12-30-row-balance/README.md) use all six stage-three
TinyViT-11M query, key and value projections. Each has 768 signed
four-bit rows on 256 channels. The same row weights as in the
[return comparison](#independent-fields-on-tinyvit) serve a different
question. Can input coding reduce an entire 256-byte payload unit
while preserving each row's maximum A4 midpoint error on the full
byte grid? Each channel independently encodes 196 positions, at one
setting across positions for the candidate assignments. The reference
contains 200,704 bits or 98 units.

| Setting | Block 0 bit savings | Blocks 1 through 5, each |
|---|---:|---:|
| Groups of 32 consecutive channels, binary or full menu | 0 | 0 |
| Binary intervals per channel | 0 to 392 | 0 |
| Arbitrary interval sizes per channel | 1,148 to 1,513 | 0 |

A feasible assignment supplies each lower bound. Integer checks of
nonnegative row prices supply the upper bounds. The full independent
upper bound also covers arbitrary encoders per channel record. In
block 0 the nonbinary assignment beats the entire binary family.
It cannot reach 2,048 bits. Thus the grouped prediction holds and
the forecast of a full unit saved by independent widths is false.
No bit saving is possible on the other five matrices.

The conclusion prices contiguous payload only. It assumes all byte
patterns can occur, including the additional signed endpoint outside
the earlier symmetric input grid. It cannot be applied to a restricted
set of reachable activations or to a task metric without a new argument.

## Storage before direct or transformed windows

[Exact finite code](../notes/core/when-a-common-reconstruction-costs-an-extra-bit.pdf) ·
[Packet criterion](results.md#when-a-common-reconstruction-costs-an-extra-bit) ·
[Transform](../literature/papers/2016-lavin-fast-convolution.md)

A buffer must answer both direct window gathers and the first
one-dimensional Winograd F(2,3) input transform. Adjacent tiles
start two sites apart. Each central pair is requested with both
signs. Two other pairs appear only as differences. Consider two
eight-bit channels and allow half an input grid step of error per
requested component. These are exact fixed packet minima.

| Overlapping tiles | Input sites | Raw bits | One common reconstruction, bits | Separate responses, bits |
|---:|---:|---:|---:|---:|
| 1 | 4 | 64 | 60 | 59 |
| 2 | 6 | 96 | 88 | 88 |
| 3 | 8 | 128 | 120 | 119 |

A difference of two uncertain coordinates can be reconstructed
directly from a triangular set of input pairs even when no shared
midpoints satisfy the same tolerance. For every odd strip length
this saves one bit across the whole strip. Every even length ties.
At two thirds of a step the common decoder also attains the smaller
price. Repeating the isolated advantage per tile is invalid.

If each site must fit a separate record, alternating which channel
loses its low bit every two sites permits 15 bits per site. This
is a static assignment. It preserves the stated intermediate
tolerance only. For the final exact linear convolution both
implementations have the same effective rows. They need a separate
comparison if intermediate rounding or timing differs.

## Window length and correction service

[Issue and write bounds](results.md#the-matrix-cost-of-a-late-attention-correction) ·
[Measured error and reference](#one-correction-across-queries)

Take the 448-channel value product on 256 byte inputs and 128
output lanes. Using seven overlapping input panels instead of
independently rounding both dimensions cuts the direct dense
reference from eight to seven issues per token. This is optimal
when every output requires all terms and returns cannot be packed.
Four issues with a routed two-of-four path leave three per token.

For 32 to 64 tokens the weighted input means take 98 issues with
channel vectors on the right. Applying the full weights takes
another 25 for a rounded byte or 74 for three numerator digits.
Ignoring additional service the first strict wins start at 42
and 58 tokens respectively. These thresholds price different outputs.

At 49 tokens the wide route already loses, 368 against 343.
The rounded route leaves at most 24 issue intervals of difference.
On an exclusive 512-byte write port, changing 14 right vectors
once needs 100 issues plus 15 load intervals. The remaining
difference is seven. Reloading an extra packed sparse weight copy
per window would cost at least 135 intervals on that port. This
rules out the cold serial configuration even before score conversion
and side reductions. These are service assumptions, not device times.

## One correction across queries

[Observation criterion](results.md#the-price-of-repairing-a-shared-error) ·
[Motivating disagreement](#value-delivery-in-the-final-attention-stage) ·
[Value smoothing control](../literature/papers/2026-li-vc-attention.md)

For a fixed attention head, average each token's normalized weight
over queries. Form that weighted sum of the original inputs, apply
the dense value projection once and subtract the mean of the
approximate head outputs already produced. Add the result to all
queries before the output projection. This removes exactly the
query-constant component of the projected error in real arithmetic.

For 14 heads and 448 inputs, concatenated weighted inputs fit in
25 issues at 256 full-width scalars per issue. A byte port need
not attain this count. An explicit alternative with integer score
rows summing to 255 takes 74 byte issues for the numerator products
using three digits. Both constructions require access to sources
after score formation. The direct weighted aggregations cost
307328 scalar products on a 49-token window. The changed score
precision, temporary sums, loads and output correction all need
separate pricing. Neither count establishes that the removable
component is large on real inputs.

[Paired measurements and controls](https://github.com/Vokerlee/tensor-inference-experiments/blob/3d6503270879aeb34cb85cafedc0524ffd0fd9df/reports/statistics/2026-12-30-query-repair/README.md) use the same frozen inputs
as the original delivery comparison. For eight unlabelled probes the
best constant shift removes 73.61% and 94.69% of the squared projected
error in the two final TinyViT blocks. Each correction acts on one
block only. All errors below use dense quantized execution as reference.

| Intervention | Block 0 projected / logit error (%) | Block 1 projected / logit error (%) | Class disagreements out of eight, blocks 0 / 1 |
|---|---:|---:|---:|
| Uncorrected | 28.94 / 20.10 | 199.00 / 134.46 | 2 / 7 |
| Uniform mean restoration | 32.26 / 24.76 | 198.35 / 132.45 | 2 / 7 |
| Recenter then quantize | 32.06 / 24.78 | 113.63 / 97.65 | 1 / 5 |
| One score profile for all heads | 19.47 / 12.26 | 71.10 / 63.99 | 1 / 4 |
| Separate profile per head | 14.87 / 7.44 | 45.86 / 26.23 | 2 / 1 |
| Integer masses and three digits | 14.87 / 7.45 | 45.86 / 26.23 | 2 / 1 |
| Integer masses and one byte | 14.94 / 7.46 | 46.67 / 27.36 | 2 / 1 |

The percentages use a single relative Euclidean norm over all probes.
The predicted majority in block 1 holds. The score-weighted correction
beats the two early controls in both norms, yet in block 0 centering
changes fewer decisions. Neither prediction measures task accuracy.
The one-byte result motivates a separate service comparison. It is
not an exact substitute for the wider aggregate.

## Value delivery in the final attention stage

[Reader criterion](results.md#value-delivery-through-attention) ·
[TinyViT](../literature/papers/2022-wu-tinyvit.md) ·
[Integer replay and probes](https://github.com/Vokerlee/tensor-inference-experiments/blob/7762f8a6519e874308d73274a24f4ed78d1044b6/reports/statistics/2026-12-30-value-delivery/README.md)

Compare the two final 448-wide blocks with four issues per
token for the value projection. Optimize common byte selection
over all 1,576,575 whole-head partitions separately at each
reader. Compare it with two retained weights per group of four
and packed activation prefixes. Lower peak ratios are better.

| Delivery | Block 0 value / projected | Block 1 value / projected |
|---|---:|---:|
| Common optimized separately | 39.13% / 39.43% | 39.42% / 39.64% |
| Routed four bits | 29.23% / 39.69% | 29.32% / 39.78% |
| Routed mixed by output | 28.58% / 39.13% | 28.67% / 39.23% |

The common path wins narrowly at the projected reader only
after reoptimization. Using 32 spare bytes for higher precision
reverses that decision again. The hardware needs per-lane
selection. The issue counts omit reordering and selector cost.

The actual attention-output norm error for routed four bits
against the dense quantized control is 28.94% on block 0 and
199.00% on block 1 over the eight probes. The latter intervention
changes seven top classes. The ratio of peak sums cannot predict
this input-specific statistic. Preserve this failure when
considering any correction. No general accuracy or timing
claim follows.

## One byte before a difference

[Minimax test and full example](results.md#precision-and-routing-at-a-vector-receiver)

Two lanes target 3x + 2y and 2x + 3y with one selected term each.
The receiver uses both rows and 0.8 times their difference.
Inputs range independently over the odd integers from −255 to 255.
A common byte costs 765 in worst absolute error. Four bits
for each input with the retained coefficients cost 792. Two
bits each reduce this to 715.2 because the missing terms no
longer cancel the surviving terms. With no difference reader
the four-bit choice wins instead.

Allowing real gains restores the four-bit choice at 8400/13.
Allowing both originals to be read and averaged before the bus
achieves 408 but erases the difference entirely. Each change
grants a different capability. This is a finite analytical
example at large distortion, not a deployment tolerance.

## When two weight contexts suffice

[Source assignment](results.md#weight-residency-and-record-lifetime) ·
[Original mask](#reusing-one-strip-on-half-the-columns)

The two wide panels can both reuse the same 24 input bytes.
Forcing them to use a single source would require three resident
panels for bounded loads at fixed record capacity. A second panel
already reads the same bytes. Use it as the source for one consumer.
Two resident contexts now suffice. At one context and one record
the saturated panel plan loses to six ordinary stationary runs.

For 1024 sites, two resident 16 KiB weight contexts and 1536 bytes
of retained activations cover a 64-tick panel load. The fixed layout
requires 56 extra byte copies per site to serve 256 single-read banks.
It uses a write fanout, a 24-byte path to the second half of the unit
and separate activation and weight reads. With local operands, empty
contexts and a compulsory initial dense fill, the program takes 4160
model ticks versus at least 4194 on the common input path. Neither
number is a device measurement.

A second read on 24 banks ties the issue rate and spends 48 extra
fresh bytes per site. The common-path comparison also loses its strict
certificate if the strip incurs 34 further ticks or the control can
omit the initial fill. No advantage over the second port or on a
trained workload has been established.

## Reusing one strip on half the columns

[Group price and excess cost](results.md#joint-support-of-a-matrix-issue) ·
[Limits of pair tests](results.md#common-lane-assignments)

Two analytical 336-input, 512-output pointwise masks have identical
pair intersections between readers and between inputs. Each reader
uses 168 inputs. With 128 output lanes and 256 shared input slots,
one mask serves m sites in 4m issues with raw activations. The
complement needs at least 4m + ceil(17m/512), even with free
spatial coding within each channel and unrestricted lane assignments.

At the four-issue target the complement needs 280 distinct inputs
in some issue. In the constructed order, retain 24 signed bytes
from the first issue. In the next two, 24 positions that the second
half need not read from the fresh input can carry the retained bytes
to that half. The first half keeps the original positions. The last
issue fits directly. The strip size is minimal in this interface.
The construction uses signed byte inputs, weights of magnitude at
most seven and integer sums exactly representable in FP32.

The 24 selectors change the destination, not the dot-product length.
A wider shared store alone cannot provide simultaneous alternatives.
These figures count issues with freely placed weights. The
[banked comparison](#when-two-weight-contexts-suffice) prices panel changes.
The constructed masks give no claim about trained sparsity.

## Two panels before pixel shuffle

[Source](../literature/papers/2022-conde-swin2sr.md) ·
[Proof](results.md#filter-incidence-at-saturation) ·
[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/f8cd61b36217a8f58bc28526f4a09e9c44af4c3f/data/swin2sr-broadcast-20261230/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/cd479b514d678a46d31c603522c08e4113e35456/reports/statistics/2026-12-30-swin2sr-broadcast/README.md) ·
[Certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/cd479b514d678a46d31c603522c08e4113e35456/reports/statistics/2026-12-30-swin2sr-broadcast/swin2sr-broadcast.json)

In Swin2SR ×2 the 64→256 convolution produces the four spatial
phases of 64 features. Round the trained weights to signed
four-bit codes per reader. Require exact sums on valid windows
for any signed inputs of magnitude at most seven. Allow arbitrary
rational features within each input channel, 128 physical lanes
and independent linear spatial bases for the readers.

| Frozen control | Certificate | Decision |
|---|---:|---|
| Two native panels | At least 326 and 323 slots | Both exceed 256. |
| Any pair serving each reader once | At least 536 slots in total | Exceeds 512. |
| Arbitrary reader rates | Bound between 227 and 228 slots per issue | Inconclusive. |

The [split construction](#free-preparation-at-64-channels) needs
two issues per site. The peak direct magnitude is 5719, so the
residue return fits. This is a transfer to trained coefficients,
not an assertion that the reference model uses W4/A4 or needs
exact phases after its final convolution. No device gain or
image-quality conclusion follows.

[Requiring low ranks together](results.md#common-lane-assignments)
did not settle the last row. At rank three, 1736 of 2016 pairs
remain possible under a necessary test. Its uniform price and
coloring give a lower bound of 226 slots. Retain the earlier 228
after rounding. The [replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ba4153b8cea1079e444dc962a27374604ab08c64/reports/statistics/2026-12-30-joint-broadcast/README.md)
uses the same codes. No schedule at 256 has been established.

## Steering or splitting

[Broadcast criterion and constructions](results.md#independent-column-routes) ·
[Earlier common direction](#free-preparation-at-64-channels)

Keep 64 input channels, 128 readers and a deadline of 16 issues
per 4×4 block. Require exact sums. Allow independent spatial
reconstruction in every reader and free reassignment of lanes.
Permute nine filters among readers in each input channel while
keeping that channel's entire singular spectrum. The required
ordinary width can cross the available 256 slots.

| Constructed tap family | Minimum width with common route | Independent routes, aligned | Independent routes, dispersed |
|---|---:|---:|---:|
| Single tap | 576 | 192 exactly | At least 304 |
| All nine taps nonzero | 576 | At most 256 | At least 304 |

In the sparse aligned case split each four-site residue class
into two pairs and send a singleton with each. Each column
uses the correct site in one issue and the singleton in the
other. A tile buffer of 8192 bytes and independent addresses
suffice for the scatter of 32-bit outputs. The dense construction
requires inverse arithmetic as well. Split reductions meet the
issue count in all four cases. The counts omit service and clock
effects and do not assume any of these patterns is trained.

## One code, two width decisions

[Stability test and both constructions](results.md#width-at-the-clipped-reader) ·
[Exact baseline](#free-preparation-at-64-channels)

For any number of independent 4×4 output blocks, use 64 input
channels, 128 readers, a 256-byte activation issue and one common
spatial direction. Both analytical banks have tap rank nine per
channel, code peaks seven and maximum absolute preactivation
3136 at every reader. Round at spacing eight and saturate to
[−127, 127]. Require at most one final code of error for all
signed inputs. This is a specified numerical contract.

| Reference | Exact ordinary width at one issue per position | At most one code of error |
|---|---:|---|
| Six readers select six separated shifts | 576 | Width 256 excluded even with position-dependent affine replacements. Two destinations suffice. |
| A triple and three nearly dependent tap pairs | 576 | Four local linear forms per channel fit width 256. The sum changes by at most six. |

The first result excludes the deadline. It does not retain the
entire issue margin of the exact bound. The second requires
formation of the local features and a modified final scale.
Neither construction measures end-to-end execution or model accuracy.

## Free preparation at 64 channels

[Width theorem](results.md#one-return-per-position) ·
[32-direction identity](results.md#ordinary-dense-blocks) ·
[Comparison with staging](results.md#staged-line-programs)

Use a 256-byte activation issue with 128 output coordinates.
One feature may mix any pixels of one channel. Take 64 independent
channels of a valid 3×3 convolution with nine independent tap rows
per channel. With magnitude-seven inputs and weights, two ordinary
directions of the earlier construction fit each issue. Two residues
modulo 65535 fit the 512-byte return. The inverse needs only division
by powers of two in the ring and the direct result is in range.

| Geometry of N complete 4×4 blocks | Ordinary lower bound | Split schedule |
|---|---:|---:|
| Independent inputs | 16N + ceil(5N/4) | 16N |
| One connected window region | 16N + 2 | 16N |

No prescribed activation forms are required for the lower bound.
It applies to real linear reconstruction, or to the same modular
identity with tap ranks modulo 257. The constructed banks admit
both. At 29–64 full-rank channels, the deadline of one issue
per site separates the interfaces. Up to 28 channels direct
window packing suffices. At 64 channels, unrestricted mixing
within two groups of 32 also suffices over a field if all that
preprocessing is free. The argument does not price this work,
weight traffic, inverse service or device time.

## Static column packets

[Rule](results.md#compiling-shared-column-fields) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/94e915ffa08976fc57f4801306bd95d778d1f353/reports/statistics/2026-12-30-column-packets/README.md) ·
[Plans](https://github.com/Vokerlee/tensor-inference-experiments/blob/94e915ffa08976fc57f4801306bd95d778d1f353/reports/statistics/2026-12-30-column-packets/column-packets.json)

Reuse the [same six projections](#independent-fields-on-tinyvit)
and keep the exact integer result and the 512-byte return.
Allow pairs of columns within each 128-column panel to pool
the four high bits of each biased partial. Fixed adjacent pairs
fail 172 times. One common permutation per panel admits all 36
panels on both banks for the entire input box. With fixed order,
contiguous groups of up to six also suffice. With only one high
bit available even a free pairing leaves 456 columns uncovered.

The count advantage of testing the input disappears. One sufficient
configuration costs 320 bytes per 16 KiB weight panel and up to 32
pair codecs per bank at full rate. Reordering the weights must be
matched by restoring the output coordinates. Neither a latency win
nor a cheaper datapath follows. The hardware choice turns on the
service cost of these alternatives.

## Independent fields on TinyViT

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/b8a91ec81dbf76baddbcf5d6ae992edb65e65501/data/tinyvit-return-20261230/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/28f001e9c1949e733a4c089a45aa170bd3532e57/reports/statistics/2026-12-30-tinyvit-return/README.md) ·
[Data](https://github.com/Vokerlee/tensor-inference-experiments/blob/28f001e9c1949e733a4c089a45aa170bd3532e57/reports/statistics/2026-12-30-tinyvit-return/tinyvit-return.json) ·
[Input rule](results.md#one-pass-activation-threshold)

Can separate spatial return fields also serve a trained projection?
In TinyViT-11M, six blocks send the same 256 codes of each token to
query, key and value projections. Quantize those weights to W4 and
the input to A8. Require the exact dot before scaling. This tests
a new projection family and receiver. It does not impose the
[constructed late bit](#choosing-a-return-for-several-projections)
or test its triangle count.

| Prediction | Observation on eight images |
|---|---|
| At least four blocks exclude some column even with arbitrary balanced input placement | All six. The full-box test excludes 264 of 4608 columns. |
| Two absolute sums admit at least 90% of row-panel pairs in one issue | All 56448. Squared norms and the oracle give the same coverage. |
| Fewer issues than a static one-or-two-pass plan even with fractional packing | 56448 against a lower bound of 59682. A complete merged reduction also uses 56448. |

The guarded integer results and final logits equal the matched
quantized reference. W4/A8 itself changed the top class on two
images. The static proof assumes independent per-column fields on
the full code domain. The preceding normalization could restrict it.
An extra serialized input scan would consume more than the margin
of 11/32 ticks per token at one issue per tick. No device speed or
population accuracy follows from this CPU test.

## Choosing a return for several projections

[Graph and exact trade](results.md#one-layout-for-several-projections) ·
[Alternative with joint decoding](results.md#grouping-return-fields)

Two independent matrix halves can serve the [spatial program](#retiled-spatial-service).
Before retaining that interface for a dense projection, check whether
its partial sums fit the separate fields. Check all readers of the same
resident activation with a single placement. For the constructed
three-reader graph the following alternatives are sufficient.

| Change to the original two 16-bit fields | Service to provide | When it works |
|---|---|---|
| Keep both fields fixed | Move 86 activation bytes between banks | Reordering is allowed between reads. |
| Change one bit owner per conflicting column | 17 and 15 bits instead of 16 each | With free output permutation, 29 configurable columns cover the peak. |
| Encode neighboring pairs | A 32-bit packet per pair on each side | Local sums and a small index decoder are available. |
| Supply the rounding correction early | A bit available to the heavier side before return | Waiting or moving the correction preserves the deadline. |
| Supply one interval bit per activation vector | The decoder lifts a residue in a known interval | At least one of the endpoints −127 and 127 is absent. |

A complete sum before return also works if a reduction across halves
is already present. The interval mode needs a fallback when both
endpoints occur. This is a designed graph and an exact payload
comparison. It does not show the frequency of conflicts or the cost
of switches on a device.

## Retiled spatial service

[Capacity proof](results.md#recycling-banks-between-tile-and-panel-order) ·
[Fixed comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/28941a368d37c1456038177c0972c8fc58fea848/data/staged-service-20261230/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/6d2d250467eaa1f14ac5fc21650e915e1972e1a5/reports/statistics/2026-12-30-staged-service/README.md) · [Trace summary](https://github.com/Vokerlee/tensor-inference-experiments/blob/6d2d250467eaa1f14ac5fc21650e915e1972e1a5/reports/statistics/2026-12-30-staged-service/staged-service.json)

The old 64-byte sink alone needs 32 ticks per 4×4 block.
Two full result buffers require 3407872 bytes. Reuse slots
across groups, schedule five vector adders on each side,
reread the skip during unused source ticks and deliver
128 bytes per active output tick. The two stores then use
1966080 and 1798400 bytes. The arithmetic comparison checks
324 input/tap pairs, signed wraps and 131072 rounding cases.
Without tile swaps 1664 port conflicts occur per overlap period.

For 12288 independent blocks the proposed cold schedule takes
330006 ticks against at least 331776 for a [staged ordinary
program](results.md#staged-line-programs). A relative clock
loss of about 0.53% consumes the margin. The unrestricted
ordinary bound is 276480. This is a symbolic replay with
a designed integer residual and reused operand ranges.
It establishes no hardware speedup or population of real requests.

For a different control, fix [the same activation panel](results.md#equal-activation-panels)
on both sides and allow joint linear reconstruction across independent
blocks. The ordinary lower bound becomes 333824 issues, leaving 3818
ticks if clocks are equal. Neither ordinary class contains the other.
These two margins cannot be added.

[The modular test](results.md#wrapped-words-and-final-codes)
uses the archived tap minor across output channels at input channel
zero. For all ten banks it survives reduction modulo 257, and its
binary valuation is at most three. Thus the same-panel lower bound
also allows affine 32-bit wraparound before the signed decode.
Eight banks admit the split byte operands. The other two have
activation peak 16 and remain outside the construction.

For [a pooled port](results.md#shared-port-without-channel-quotas),
use the first value of every channel pair in the [archived rank
bounds](#tolerance-at-the-residual-output). All are positive for
the reference filters. In the exact real comparison R=C=128.
This gives 331776 ordinary issues against 330006 modeled ticks.
The same numerical floor as in the staged proof follows here from
different assumptions. The positive real certificates do not
establish modular rank on every channel.

## Tolerance at the residual output

[Rank test](results.md#tolerant-filter-rank) ·
[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/cfeb7168355eef3ce4949a945fe7716289269481/data/tolerant-rank-20261230/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/bd913d9b3ad6e91e884c2a6bac60236f275badd4/reports/statistics/2026-12-30-tolerant-rank/README.md) · [Channel bounds](https://github.com/Vokerlee/tensor-inference-experiments/blob/bd913d9b3ad6e91e884c2a6bac60236f275badd4/reports/statistics/2026-12-30-tolerant-rank/tolerant-rank.json)

At least three of five passes per cohort were predicted.
All ten banks pass. The layer-specific lower bounds range from 12 to 92
of 128 input channels retaining full tap rank in every
stationary replacement at one code of slack. One such
channel suffices for the [isolated patch comparison](#cold-residual-finish).
The computation reused earlier weights and a designed
receiver. It establishes neither deployment quality nor
the same restriction for position-dependent replacements.

## Cold residual finish

[Argument](results.md#when-final-codes-identify-a-row) ·
[Receiver test](https://github.com/Vokerlee/tensor-inference-experiments/blob/c032ebb01a19acc28de388640c260bbecb0e532b/reports/statistics/2026-12-27-tied-receiver/README.md) · [Boundary checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/c032ebb01a19acc28de388640c260bbecb0e532b/reports/statistics/2026-12-27-tied-receiver/tied-receiver.json) ·
[Comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/7fdc95a5eaad629507f43beea6ff14665d2ec216/reports/statistics/2026-12-27-residual-finish/README.md) · [Timing](https://github.com/Vokerlee/tensor-inference-experiments/blob/7fdc95a5eaad629507f43beea6ff14665d2ec216/reports/statistics/2026-12-27-residual-finish/residual-finish.json)

The affine criterion holds on all 1280 rows of the two filter
cohorts with a designed residual and an exact clipped-code
contract. Include a separate single-access skip store with 550
slots and read it three ticks ahead. Delaying to the spatial
drain collides. One fewer slot overwrites a live value.

For 16384 independent patches, modeled finish including cold
weights and final codes is 136500 ticks against at least 139264
ordinary shared-direction issues. The strict comparison starts
at 43 full groups. A mask example with shared pixels is analytical
only. Neither study measures a decoder, clock frequency or area.

## Dense reblocking

[Theorem](results.md#dense-filtering-widths) ·
[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/1fe6bf65fc6566b8b80bdb8c794dfb388cc6abcd/data/dense-operands-20261227/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/77044b5aa124f591b42347ff1c3a8ca899882440/reports/statistics/2026-12-27-dense-operands/README.md) · [Witnesses](https://github.com/Vokerlee/tensor-inference-experiments/blob/77044b5aa124f591b42347ff1c3a8ca899882440/reports/statistics/2026-12-27-dense-operands/dense-operands.json)

All five SDXL development and five SD 1.5 transfer layers
have more than 65 admissible byte directions. None can
span any of the five critical rectangle spaces. One layer
has 91 choices but rank 42 of 49 on a 5×5 output. Every
transfer filter accepts the same signed second row for
the paired alternative. The transfer changes weights within
the same decoder design. It does not measure chip time.

## Paired spatial service

[Theorem](results.md#two-returns-before-an-exact-division) ·
[Fixed comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/da7b08479fed2b166709aa7b132869b5e6352228/data/paired-spatial-20261227/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/a60b436a94d25e3735a212535feb725bab702b4f/reports/statistics/2026-12-27-paired-spatial/README.md) · [Inputs](https://github.com/Vokerlee/tensor-inference-experiments/blob/a60b436a94d25e3735a212535feb725bab702b4f/reports/statistics/2026-12-27-paired-spatial/paired-inverse.json) ·
[Port trace summary](https://github.com/Vokerlee/tensor-inference-experiments/blob/a60b436a94d25e3735a212535feb725bab702b4f/reports/statistics/2026-12-27-paired-spatial/paired-path.json)

Do the first exact halving at the matrix pair. The second row
fits a signed word on every bounded patch for all 640 previously
tested filters. Using its parity removes 8 KiB of carry state.
The opposite sign choice fails on every layer. This changes
the interface using the same weights, without a new cohort.

The paired path delivers each subsequent group of 256 tiles
in 2048 ticks with independent ports. Four groups including
cold loading and drain take 13617 ticks. A shared source
and sink need at least twelve ticks per tile at this traffic.
One access per ring bank needs at least sixteen. These are
model ticks with prequantized inputs and transformed weights.
Larger dense transforms can bypass the independent patch bound
if their operands fit.

## Binary returns on trained spatial filters

[Derivation](../notes/core/choosing-integer-convolution-precision-before-inputs-arrive.pdf) · [TeX](../notes/core/choosing-integer-convolution-precision-before-inputs-arrive.tex) ·
[Carry law](results.md#binary-returns-for-an-integer-winograd-inverse) ·
[Fixed comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/34e2cc4d9044a9d92b9a334d1ef9e432569c6252/data/winograd-carry-20261227/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/7f11a2f1bd879218ed0b162b5d375f97ec567b88/reports/statistics/2026-12-27-winograd-carry/README.md) · [Probes](https://github.com/Vokerlee/tensor-inference-experiments/blob/7f11a2f1bd879218ed0b162b5d375f97ec567b88/reports/statistics/2026-12-27-winograd-carry/winograd-carry.json)

One field bit becomes final after each of four edge pairs.
Each pair has a duplicate parity bit. Using it preserves
the signed spatial result even when a corner cannot spare a bit.
Direct, odd and binary inverses agree on 545 bounded cases.
All four field deletions are observable.

At four-bit weight peak seven, the five 128-to-128 spatial
filters in the last three SDXL decoder residual units admit
these largest common activation codes over the full patch box.

| Unit and convolution | 0.2 | 1.1 | 1.2 | 2.1 | 2.2 |
|---|---:|---:|---:|---:|---:|
| Independent signed 16-bit products | 3 | 5 | 4 | 5 | 3 |
| Joint binary, odd modulus or direct | 13 | 15 | 16 | 16 | 14 |

On each layer an explicit integer patch defeats raw signed
truncation. An exact endpoint envelope also compares quantizers
at fixed return width. With free per-filter peak selection,
direct convolution wins on every layer. Even unlimited result
width leaves a transformed-operand penalty. Preserve the joint
packet for a fixed numerical contract. The tests use trained
weights but no model-level task, cycle or energy measurement.

## Shared value sum and signed partials

[Fixed test](https://github.com/Vokerlee/tensor-inference-experiments/blob/5fb2d7bbd4bcebd0206d43754e74630ea4267ac6/data/shared-value-sum-20261227/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/47c6b18f9e25a85f62e59f7f76131f668a1bba1a/reports/statistics/2026-12-27-shared-value-sum/README.md) · [Data](https://github.com/Vokerlee/tensor-inference-experiments/blob/47c6b18f9e25a85f62e59f7f76131f668a1bba1a/reports/statistics/2026-12-27-shared-value-sum/shared-value-sum.json) ·
[Integer limit](results.md#one-more-observation-of-the-value-matrix)

An independent search over complete signed dot-product
observations attains the predicted best nonlinear decoder
errors on five small cases. Sorted code enumeration checks
162 combinations of length, lane cap and sum budget.
For 1,032 full-width inputs, shared-sum correction passes
4,128 exact centered-product checks. Omitting correction
changes 3,963. The two-choice integer encoder uses only
group counts and sums.

The DINOv3 development archive from the
[earlier comparison](#choosing-the-normalization-target)
tests a different question with common quantized values and
exact local masses. Full blocks have 128 keys. Relative
output errors are percentages of the reference product norm.

| Method | 256 | 512 |
|---|---:|---:|
| Fixed unit, two choices with shared sum | 0.852 | 0.556 |
| Peak unit, divide by quantized sum | 0.326 | 0.392 |
| Peak unit, nearest with shared sum | 0.190 | 0.155 |
| Peak unit, two choices with shared sum | 0.192 | 0.156 |

At the peak unit nearest rounding overflows signed 16-bit
partials on 285/551 and 1,529/2,124 positive-mass blocks in
natural key order. The shared sum corrects a completed product.
It cannot by itself repair a discarded carry.

Reject the standalone fixed-unit path despite its uniform
guarantee. Prefer ordinary nearest rounding with the sum for
this diagnostic. The numbers are two resolutions of one
image. They neither measure a network task nor a device.

## Choosing the normalization target

[Fixed predictions](https://github.com/Vokerlee/tensor-inference-experiments/blob/9299b7565322c4fbb7d94e45a8fc942db4b03403/data/score-phase-20261227/README.md) ·
[Controls](https://github.com/Vokerlee/tensor-inference-experiments/blob/8c9be1401923b376105aa9129d486c5418674720/reports/statistics/2026-12-27-score-phase/README.md) · [Data](https://github.com/Vokerlee/tensor-inference-experiments/blob/8c9be1401923b376105aa9129d486c5418674720/reports/statistics/2026-12-27-score-phase/score-phase.json) ·
[Packet bound](results.md#when-one-possible-maximum-step-changes-a-packet)

Five rows in 128 words survived 1,351,680 coefficient comparisons
including every possible expiration. Histograms matched the final
integer rule on 64 constructed streams. Online rescaling of
earlier rounded sums changed all 64.

That exactness does not select a useful rule. Reconstruct a score
grid from 288 stored DINOv3 probability rows at each of two
resolutions of one image. At zero grid offset the relative
Frobenius errors against the original normalized product with
values were as follows.

| Resolution | Grid alone | Final integer rule | Local integer rule with exact block alignment |
|---|---:|---:|---:|
| 256 | 0.166% | 0.642% | 0.375% |
| 512 | 0.158% | 1.941% | 0.393% |

Both offsets at both resolutions place coefficient rounding
above grid error. Keep the exact packet limit. Reopen the choice
of arithmetic and price alignment. The sampled head has width
64, the packet construction uses 40. Only the numerical rule
transfers. Neither original logits nor task accuracy are known.

## Grouped rows in a latent denoiser

[Fixed test](https://github.com/Vokerlee/tensor-inference-experiments/blob/1c96a7ecb8812ce972ce2eb1edf665773443609a/data/sd15-grouped-rows-20261227/README.md) · [Ledger](https://github.com/Vokerlee/tensor-inference-experiments/blob/bb1d6d414d9bdbeb288700d63c54acf50f7671cf/reports/statistics/2026-12-27-sd15-grouped/README.md) · [Counts](https://github.com/Vokerlee/tensor-inference-experiments/blob/bb1d6d414d9bdbeb288700d63c54acf50f7671cf/reports/statistics/2026-12-27-sd15-grouped/sd15-grouped.json) ·
[Release theorem](results.md#matrix-returns-under-row-releases)

All 282 matrix weights in the SD 1.5 UNet directory are accounted
for. One 64 × 64 latent invocation including attention uses
20,716,123 padded issues in the proposed integer model.
Under arbitrary signed codes bounded by 63, four rows of width
320 share one anchor packet. Each completed integer output
can take its own row scale. The full byte range can require
a difference of 254, which forces a format check or fallback.

For 4,096 rows the 320-to-2560 expansion costs 125,450 slots
including staging and serialized weight loads versus 163,840
padded issues. At 1,024 rows the 640-to-5120 counterpart costs
128,010 versus 122,880. The different decisions were predicted.
Only ten sites qualify under that charge. Their total margin
is 1.1488% of the matrix reference, or 1.2058% after granting
each ordinary product a free choice of orientation. Retain the
compiler option. These counts do not support a dedicated unit.

With free orientation the score products take 5,721,424 issues
for at least 5,720,964 returns if every score crosses a 128-word
interface. A fused consumer changes this requirement. All times
are conditional on the specified ports. No end-to-end inference
quality or measured device latency follows from the directory.

## Cache and issue compatibility

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/660cd228293f8b8434354adcfa8885e273cb2672/data/temporal-issue-20261227/README.md) · [Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/8b85196b218abf1c1b88ac847c0d347330d7fa2f/reports/statistics/2026-12-27-temporal-issue/README.md) · [Output](https://github.com/Vokerlee/tensor-inference-experiments/blob/8b85196b218abf1c1b88ac847c0d347330d7fa2f/reports/statistics/2026-12-27-temporal-issue/temporal-issue.json) ·
[Issue condition](results.md#when-padded-issues-reverse-the-product-decision)

Rational expansion against direct taps verified ordinary programs
on 700 small cases and every one of 218 selected replies.
A split of the early weight sums fits eight signed bits in the
three-issue construction. The four-issue templates as emitted
need up to ten bits by the independent-coefficient bound.

Of 100 calls in a prior Wan decode, 19 dense temporal calls
combine two cached planes with a new pair. All have at least
256 channels. No call admits a move at either port width even
with known scale, testing zero, one and two spatial transforms.
The exceptional 48-channel layer has no pair. This excludes the
targeted factorization on these calls. Avoid inferring use from
channel counts alone.

## BF16 memory step

[Fixed test](https://github.com/Vokerlee/tensor-inference-experiments/blob/0458d0fa555f4051c330d31649178d1d7220b849/data/side-record-20261227/README.md) · [Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/50d0c0ce4a6943cbdbd9bf554b4cb1baf67bd926/reports/statistics/2026-12-27-side-record/README.md) · [Output](https://github.com/Vokerlee/tensor-inference-experiments/blob/50d0c0ce4a6943cbdbd9bf554b4cb1baf67bd926/reports/statistics/2026-12-27-side-record/side-record.json) ·
[Theorem](results.md#when-four-bits-cannot-meet-the-lane-budget) · [Earlier compiler](#ordered-projection-registers)

Of 34,302 signed BF16 words in range, the eight shifts give
445 profiles. A finite check uses those profiles, including
the missing quarter steps above 64. It enumerates translated
images independently of the interval proof. Of 216 normalized
maps below 21 states, 196 have a single reply meeting every
admissible mask. For the other 20 two replies suffice. This
forces at least 56 visits for 112 channels.

The 21-state program needs 42 visits and the 15-state control
uses 56. Adding 208 new channels then requires one or two
256-lane issues respectively in the worst case. Separated
weights permit 15 states at 42 visits with independent output
coefficients. In all three cases 4,096 generated integer entries
matched direct products. The same run verified the signed
bounds for the [packed INT4 stream](results.md#period-and-deadline-at-a-join).
These are logical record sizes and exact arithmetic checks.
They exclude the physical cost of the live early products.

## Ordered projection registers

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/4019002e8ea72276dca2f23b76ccd1c5168dde2d/data/ordered-join-20261227/README.md) · [Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/028e46e212ba77efbf3592668f5bc1788c7c876b/reports/statistics/2026-12-27-ordered-join/README.md) · [Output](https://github.com/Vokerlee/tensor-inference-experiments/blob/028e46e212ba77efbf3592668f5bc1788c7c876b/reports/statistics/2026-12-27-ordered-join/ordered-join.json) ·
[Theorem](results.md#two-reads-for-ordered-quantizers) · [Earlier projection](#mobile-scale)

The [join](results.md#the-price-of-a-late-branch) fixes which
channels are available. The compiler returns native products
and a register layout. A separate enumerator allows arbitrary
read masks satisfying the subset capacity tests. Of 756 cases,
315 were infeasible. On all other cases the program met the
relaxed lower bound. Testing the signed corners checked 23,558
channel profiles for those cases.

With 96 or 224 ready channels, three INT4 or five INT8 early
issues respectively replace four or eight single-read issues.
Across 26,112 synthetic outputs the integer mismatch count was
zero. Removing one required register changed 8,700. This checks
both regular and irregular steps. It gives no timing or task
quality evidence. Test the service limit separately.

## Cold projection

[Cost proof](results.md#one-window-for-all-output-panels) ·
[Earlier transfer](#mobile-scale) · [Single panel](#one-active-weight-tile)

Hold one active 256 by 128 tile for the entire 320 to 1280
projection. The ten panels require at least 50 loads of 64
weight rows and 980 issues. At 32 exclusive ticks per load
this costs 2580 ticks before any preload. With 12 early ticks
from empty both loaders leave 2568. With 140 early ticks the
optima are 2449 for ordinary prefix writes and 2440 for indexed
writes. With 176 they are 2436 and 2404. The largest of
these gains is about 1.31% of the ordinary remaining horizon.
This comparison rules out scaling the panel gain tenfold.

These figures follow from a cold analytic model, not the
independent image replay. They assume the first 48 positions
are available at the start of the early window, a common
unknown conversion and serialized loads. They do not measure
the upstream delay or final inference time.

## One active weight tile

[Derivation](results.md#choosing-a-refill-destination) · [Calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/7e2cca992886a125cf553cf2d1d8cfbd63a1939d/reports/statistics/2026-12-26-mobile-scale/issue.json) ·
[Earlier arithmetic check](#mobile-scale)

Consider one 256 by 128 W8 panel, 48 buffered rows, one final
row and a 256-byte exclusive refill path per tick. The last row
requires two issues. With 48 early issues and 48 pending records,
a selectable 64-row destination admits 82 post-disclosure ticks.
A fixed single-slot load requires 118. Rewriting longer prefixes
brings ordinary software to 114. At 192 early slots and records
a fixed slot also attains 82. In the 12-tick gap from the
independent feed, the one-slot comparison is 127 versus 118.

This is a post hoc model. The program can be implemented with
existing addressed writes if the input groups can also be
aligned. With a fixed loader the proposal adds a destination
selector and matching operand routing. Hidden loading, early
weight replacement and independent decoding paths need separate
pricing. The example by itself implies no network speedup.

## Mobile scale

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/0544be3ed18e7d84586c2454b543e25b225fe26d/data/mobile-scale-20261226/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/7e2cca992886a125cf553cf2d1d8cfbd63a1939d/reports/statistics/2026-12-26-mobile-scale/README.md) · [Output](https://github.com/Vokerlee/tensor-inference-experiments/blob/7e2cca992886a125cf553cf2d1d8cfbd63a1939d/reports/statistics/2026-12-26-mobile-scale/mobile.json) ·
[Calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/7e2cca992886a125cf553cf2d1d8cfbd63a1939d/reports/statistics/2026-12-26-mobile-scale/issue.json) · [Rule](results.md#one-early-issue-for-four-scales)

[MobileNetV2](../literature/papers/2018-sandler-mobilenetv2.md)
offers a 320 to 1280 pointwise projection selected by shape.
Each W8 panel retained every input channel. One partial K256
issue used four predicted shifts. The other corrected three
groups and included the untouched tail. On one input, all
62720 integers and 1000 logits matched ordinary late conversion.
Omitting subtraction changed 61350 head entries. Quantization
itself changed logits relative to the higher precision control.

A separate producer leaves room to prepare 480 packets. The
plain split leaves 500 late issues compared with 980 for waiting.
On this same trace, spending 96 further early issues on the
current step left 406. Direct forecasts left 416, preview 404.
These assignments were compared after seeing the trace. In
a serialized control both programs need 1568 issues. Timing
depends on operand and result service. This does not estimate
device time or accuracy on a population.

## Saturating projection

[Frozen check](https://github.com/Vokerlee/tensor-inference-experiments/blob/36a054b9f45e58f9a37ca59176c4b03fdf79e3a9/data/context-masks-20261226/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/1201c26b5ef328f0f7909d708e99c5086e74120d/reports/statistics/2026-12-26-context-masks/README.md) · [Rank](https://github.com/Vokerlee/tensor-inference-experiments/blob/1201c26b5ef328f0f7909d708e99c5086e74120d/reports/statistics/2026-12-26-context-masks/masks.json) ·
[Service](https://github.com/Vokerlee/tensor-inference-experiments/blob/1201c26b5ef328f0f7909d708e99c5086e74120d/reports/statistics/2026-12-26-context-masks/retarget.json) · [Proof](results.md#how-many-packets-can-share-a-correction)

The [single-bias schedule](#service-through-the-second-projection)
failed under input saturation. On a restricted gated domain
with a separate common shift, one correction per mask and
panel recovers all 262144 final entries. The joint W8 rank
certificate makes every bias cover at most 32 packets for
some shift even with arbitrary reassignment of early guesses.

A 64 KiB table with a read and a write per tick, prepared with
128 matrix issues, attains a 4225-tick issue horizon. One active
bias with three exclusive ticks per new value needs at least
4271 ticks even granting free regrouping. With fully hidden
changes software matches the table. The masks and shifts are
specified inputs. Natural incidence, early service and actual
retargeting cost are separate conditions.

## Service through the second projection

[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/294a1c3cb241053bdb746c5ac3c476082717dd93/reports/statistics/2026-12-26-context-service/README.md) · [Calendars](https://github.com/Vokerlee/tensor-inference-experiments/blob/294a1c3cb241053bdb746c5ac3c476082717dd93/reports/statistics/2026-12-26-context-service/calendar.json) ·
[Arithmetic](https://github.com/Vokerlee/tensor-inference-experiments/blob/294a1c3cb241053bdb746c5ac3c476082717dd93/reports/statistics/2026-12-26-context-service/repair.json) · [Proof](../notes/core/when-a-late-bias-frees-matrix-issue-slots.pdf) · [TeX](../notes/core/when-a-late-bias-frees-matrix-issue-slots.tex)

Continue the [W8 expansion](#context-expansion) through a
requantized residual and the next pointwise matrix. Both weights
are trained. Inputs and the activation rule belong to an integer
deployment model. Adding the projected common shift before
rounding agrees in 262144 final entries. Clipping the input
sum first changes 122539 of them.

For 2048 complete positions per owner and one vector packet per
tick, 1921 early results use 983552 bytes. With ordinary mutable
bias the post-reply issue horizon falls from 6146 to 4225 model
ticks. This is optimal under the two charged bias products and
listed issue rules. At one vector packet per two ticks the same
advance can save at most two ticks in the program. The timing
comparison excludes any delay of the reply itself, which can
eliminate the saving. A dedicated bias add is unnecessary when
the programmable affine stage already admits the rewrite.

## Context message order

[Proof](results.md#the-price-of-sending-before-pairing) ·
[Reused measurements](https://github.com/Vokerlee/tensor-inference-experiments/blob/6b10184e5faca78689639c124b066815d222e4f2/reports/statistics/2026-12-26-global-context-cut/README.md)

Keep the [global context](#shared-source-context) but fix the
input by channels and both outputs by positions throughout.
On a restricted family of sixteen windows the exact BF16
answer requires 64 transfers for simultaneous independent messages.
Pairing the missing signs first and exchanging the two local
distances afterwards takes 34. This deduces a new fact from the
existing distance checks, without another network trial.

On the full input box at high accuracy the one-exchange
coefficient is 163840. Two ordered messages give 147456 to
147463. Two exchanges give 131072 to 131088. This is a different
accuracy regime. No dedicated port or time advantage follows.

## Context expansion

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/06685a8152411f20a54d9159fa80388a2e642210/data/context-expansion-20261226/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/4fa6c806eb2e36a7111340d02981d7e6a3f2cf62/reports/statistics/2026-12-26-context-expansion/README.md) · [Minors](https://github.com/Vokerlee/tensor-inference-experiments/blob/4fa6c806eb2e36a7111340d02981d7e6a3f2cf62/reports/statistics/2026-12-26-context-expansion/expansion.json) ·
[Anchor proof](results.md#anchors-across-a-projection)

Keep the [trained context](#shared-source-context) and open only
the next previously unexamined expansion. Both 128 by 32 cross
blocks have rank 32 before and after the prescribed W8 conversion.
At exact integer accumulators, 4096 independent positions and
channel outputs, 512 transfers at A4 and 1024 at A8 are necessary
and sufficient. A shared signed-byte residual costs no additional
transfers. This is a separate deployment contract, with no clipping
or downstream accuracy assertion.

With the same inputs and token outputs a specific integer
weighted update takes at most 258 or 515 transfers respectively,
plus 64 to copy missing W8 rows if needed. These are different
final ownership requirements. The trained model itself is not
evaluated for task accuracy or latency.

## Shared source context

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/12a860199448efef6a0db3603888cee94ba82463/data/global-context-cut-20261226/README.md) ·
[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/6b10184e5faca78689639c124b066815d222e4f2/reports/statistics/2026-12-26-global-context-cut/README.md) · [Certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/6b10184e5faca78689639c124b066815d222e4f2/reports/statistics/2026-12-26-global-context-cut/certificate.json) ·
[Direct check](https://github.com/Vokerlee/tensor-inference-experiments/blob/6b10184e5faca78689639c124b066815d222e4f2/reports/statistics/2026-12-26-global-context-cut/audit.json) · [Extension](https://github.com/Vokerlee/tensor-inference-experiments/blob/6b10184e5faca78689639c124b066815d222e4f2/reports/statistics/2026-12-26-global-context-cut/transfer.json) ·
[Source](../literature/papers/2026-timm-gcresnet-context.md) ·
[Proof](results.md#placing-a-common-source)

The GCResNet-50t context block was selected before inspecting its
coefficients. The trained score and the value share each input.
Both channel halves passed the rank tests. Six hidden coordinates
are active at the specified input. The high-accuracy coefficient
is between 8203 and 8204 for channels. At most 15 suffice by token.

At exact final BF16 on a specified binary family, all 1793 frozen
distance tests succeed. Sixteen instances need at least 15 lines
by channel and at most two by token. Independently recomputing
the four token counts gives the same 229,504 decisions.

A subsequent result replaces the binary family with the full
input box [0,2] at common absolute error on the unrounded result.
For tolerances from 3807686 × 2⁻³² inclusive to 0.231666561
exclusive, 15 lines are still necessary by channel and four
suffice by token. Each line carries 256 bytes. Both bounds keep
the output partition equal to the input partition. They do not
establish an advantage if an extra conversion is required.

## Reversible taps

[Report](https://github.com/Vokerlee/tensor-inference-experiments/blob/121000d0b54b6d5893de0e9861a30923336661f8/reports/statistics/2026-12-26-bf16-tap-service/README.md) · [Coverage](https://github.com/Vokerlee/tensor-inference-experiments/blob/121000d0b54b6d5893de0e9861a30923336661f8/reports/statistics/2026-12-26-bf16-tap-service/coverage.json) ·
[Schedules](https://github.com/Vokerlee/tensor-inference-experiments/blob/121000d0b54b6d5893de0e9861a30923336661f8/reports/statistics/2026-12-26-bf16-tap-service/service.json) · [Decision rule](results.md#taps-after-reuse)

The two encoders preserve every scalar digit under coarsening
and the exact BF16 bypass. The physical schedule reuses three
columns. The two grouped records need 578 aligned scratch lines
per 256 interior sites. The independent six-bit reader needs
602, and a shared raw ring 758. A live external source reduces
the local requirement to 369 with 128 MiB of extra reads.

On a dedicated scratch line per cycle even the raw reservation
fits the compute lower bound of a dense 128-square array.
The code is a compiler option. A time benefit requires contention
or greater compute throughput and enough decoder service.
This is the previous block interface, with no new model transfer.

## TAESD shared input

[Fixed test](https://github.com/Vokerlee/tensor-inference-experiments/blob/e13b68ab0974bab610065a6b4e5573384f2513b0/data/taesd-shared-input-20261226/README.md) ·
[Result](https://github.com/Vokerlee/tensor-inference-experiments/blob/19d70a11177ffe38e35fca75addda11d94b9c113/reports/statistics/2026-12-26-taesd-shared-input/README.md) ·
[Address check](https://github.com/Vokerlee/tensor-inference-experiments/blob/19d70a11177ffe38e35fca75addda11d94b9c113/reports/statistics/2026-12-26-taesd-shared-input/rings.json) ·
[Derivation](results.md#identity-path-storage)

The three convolutions and identity path now share one input.
On a fixed family the main branch alone has one answer while
38 lanes retain distinctions through the skip. At 84 KiB the
derived worst case requires at least 298 extra source visits
in any order and 102,868 with raster first visits if no auxiliary
store is available. The lower bound of 95,318 bytes without
repeats **fails to exclude 128 KiB**. The first two filters were
held out from the earlier receiver check. This is the same decoder.

A shared raw ring saves 84,224 bytes but increases a direct tap
from 41 to 128 bytes. The next comparison needs both sizes and
physical access costs. The full decoder input domain and output
quality remain outside this block test.

## TAESD residual output

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/bcab5ab3c02152fc1d974daabcee709cdbfa870d/data/taesd-receiver-20261226/README.md) ·
[Evidence](https://github.com/Vokerlee/tensor-inference-experiments/blob/5c4f7a2e160e7652ac187a6f8e28c078afa0f2e0/reports/statistics/2026-12-26-taesd-receiver/README.md) ·
[Proof and later deduction](../notes/core/the-distance-between-activation-scales.pdf) ·
[Decoder source](../literature/papers/2026-ollin-taesd.md)

A 1024 square with 64 nonnegative channels and a BF16 packet
after addition and ReLU admits a raster program in 69,376 bytes
for 0–7. With 0–15 every one-visit program needs at least 79,283
bytes. Keeping 0–15, a two-stripe program fits 69,632 bytes with
1,418 repeated source visits. A full ring uses 85,760 bytes.
The new graph and its selected weights passed the predicted
test. The arithmetic audit uses the same inputs.

The 68 KiB memory budget covers all working state. Source replay
requires an existing copy. The programmable interface admits
independent activations and skip. This says nothing about reachability
from one latent or final RGB quality. Switching digit ranges can
change the answer.

## Two normalizers

[Two programs](../notes/supporting/two-orders-between-residual-normalizers.pdf) ·
[Original operator](#one-shot-delivery) · [Controls](../code/README.md)

Assume addressable inputs and skip, a materialized residual sum
and fixed FP32 reduction operations. Above six common site-vector
transfers per position, the partial-row raster uses 382,602 extra
line transfers. At the same fast budget of 128 KiB, the split
program uses 3,108 with a compatible row tree or 524,836 with the
stated serial reload strategy. With 175 KiB a full raster can avoid
these auxiliary transfers. These are constructive counts based
on the same trace geometry. The actual SDXL kernel tree, device
capacity and throughput were not measured.

## One-shot delivery

[Traffic law](results.md#source-order-and-auxiliary-traffic) ·
[Layout and audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/8898fc3c48969d5d8bd00c352f07d9083f225c79/reports/statistics/2026-12-25-sdxl-window-frontier/README.md#one-shot-producer-and-auxiliary-memory) ·
[Producer and receiver constraints](program/derivations/producer-order-decision.md)

Reuse the same coefficient certificate as [window replay](#window-replay).
Allow an auxiliary store but supply each input only once. With 128 KiB
locally and 256-byte transfers, the raster requires at least 40,880
writes in the worst case. Two opposed stripes use 530 writes and
530 reads. The split needs at least 96,886 auxiliary bytes. A raster
already fits with 48,128. The stack uses 135,680. Both programs are
admitted at that last capacity.

The line layout differs from byte-packed replay. Staging and serial
conversion are allowed. The follow-up tests the boundary addresses
and small streams, without another model run. Upstream normalization,
the skip and the following reduction prevent assuming a free change
of order. No speed or whole-block traffic ratio follows.

## Window replay

[Prediction](https://github.com/Vokerlee/tensor-inference-experiments/blob/752505c659ba5e4b911c10d5273b6d197cd83511/data/sdxl-window-frontier-20261225/README.md) ·
[Audit and reference program](https://github.com/Vokerlee/tensor-inference-experiments/blob/6ee7019d076b973a632b0e1de8c8372b75a2073e/reports/statistics/2026-12-25-sdxl-window-frontier/README.md) · [Proof](results.md#unfinished-windows)

A proposed W8A4 rule on the last square SDXL decoder convolution
passed the four corner-rank and 4,608 offset tests. The known trace
fixed the shape. The prediction used a different trained filter
from the RGB study. Two arithmetic implementations audit the same
case. The original prediction gives 151,204 bytes. A later geometric
improvement gives 151,576. The output is before residual addition.
This is no test of reachable latent inputs or image quality.

At 128 KiB a one-visit program fails. Two opposed stripes and a
live source suffice with 1,510 extra visits. The same fixed prefix
requires at least 1,304 repeats. Neither number establishes a need
for new circuitry. The records use byte packing with serial staging.

## Packed activation stream

The [calendar check](https://github.com/Vokerlee/tensor-inference-experiments/blob/4d6e62f2fcdfa3dd59fb19b8e9ff64894e0ebbe5/reports/statistics/2026-12-25-activation-prefix-storage/README.md)
compared 190,208 choices of omissions and groupings. One compiled
program attained every prefix minimum in each of 5,492 feasible
cases. Another 14,251 full-slot-rank cases failed the initial
matching test. The [proof](results.md#storage-and-traffic-in-one-program)
covers adaptive programs beyond this enumeration.

A [packed implementation](https://github.com/Vokerlee/tensor-inference-experiments/blob/d314dd9eb94a36aaa1cbaefca7df67d4c304ff8b/reports/statistics/2026-12-25-activation-prefix-storage/README.md#packed-execution-of-the-17-row-case)
sent the compiled rows over an explicit byte interface. With two
early bits the largest group needs four 80-byte and twelve 64-byte
replies. With a writable record at the source the same 1,088 bytes
can be sent in seventeen 64-byte transfers. The last uses no extra
read. The first path needs its initial record at the receiver.
The [design comparison](program/derivations/activation-record-placement.md)
accounts separately for moving this record. The example verifies
output identity on specified patterns, without task or device timing.

## Adaptive read test

The [independent decoder search](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d35fa25466b5e2e6b390ef5ac8b9f55f1188d07/reports/statistics/2026-12-25-activation-replay/README.md)
allows an arbitrary bit of early state and later choices of
addresses depending on earlier replies. It agrees with the
[late selection test](results.md#when-an-address-can-replace-advance-information)
in 39 positive and 59 negative cases. Equal requests break the
necessity implication outside the stated class.

For an exact offset-dependent four-bit readout, one of 17 byte
rows can be skipped using 16 adjacent-address choices. One
128-lane stripe needs 64 extra bytes instead of 128 at the
encoding boundary. The original 2,176 bytes must remain available.
The coded path performs 49 row conversions instead of 17 and
32 row XORs. No hardware throughput or application quality follows.

## Retention compiler

The [independent acquisition search](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d35fa25466b5e2e6b390ef5ac8b9f55f1188d07/reports/statistics/2026-12-25-activation-replay/README.md)
enumerates 133,025 legal schedules on 12,650 calendars. For each,
the [reverse assignment](results.md#one-schedule-for-every-storage-cut)
attains the minimum live count at every cut. This checks the
implementation against a direct schedule search. The stronger
statement for arbitrary encoders relies on the proof.

## Response profile program

The [65-byte implementation](https://github.com/Vokerlee/tensor-inference-experiments/blob/4dc29981f468e10be1dd3172dcfd6f77915542dd/reports/statistics/2026-12-25-activation-profile/README.md) verifies the
[distortion comparison](results.md#distortion-under-limited-early-memory)
on the moderate peak family. It stores 115 four-bit indices and
12 five-bit indices. On the specified probe law the mean decoder
has expected squared error 1285769/155232. The median decoder
has error 34721/2772. Both reconstruct the requested code in its
own units. The program can use static profile tables.

This constructive upper bound concerns emulation of a delayed
activation rule. The [integer experiment](#causal-activation-scales)
uses a different 65-byte record to minimize input error. It cannot
inherit these two costs.

## Causal activation scales

The [fixed-code and recoding controls](https://github.com/Vokerlee/tensor-inference-experiments/blob/afc1f10971a337b78f11a8f0753da7f59ca81270/reports/statistics/2026-12-25-activation-beats/README.md) show why fitting
an existing scale is a weak comparator. A four-candidate program
with clipping reverses the simple split result on the common grid.

On 9,408 archived positions from one image, the
[matched W8 comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/afc1f10971a337b78f11a8f0753da7f59ca81270/reports/statistics/2026-12-25-activation-lift/README.md) allows clipping on both paths.
The [integer-compatible split](results.md#early-activation-conversion)
reduces squared output error by 8.3–17.9% across three blocks
relative to one BF16 scale with four proposals. It loses to the
sixteen-proposal late anchor. Its relative L2 errors of 19–25%
on the isolated contribution do not validate A4 for the network.

The same report verifies a 677-bit prefix lower bound for
returning the exact integer result of the delayed rule on each
of these W8 matrices. The inputs for that proof are constructed.
Neither that bound nor the captured positions measure device time.

## Binary scale test

The [integer certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/2d99245a962e0bfdc6c379b50113aa5cfa9b9b37/reports/statistics/2026-12-25-activation-cut/README.md) verifies the
[separation condition](results.md#scale-choice-across-a-stream-boundary)
for three trained W8 projections. Each has 96 rows and uses the first
256 input columns. A common late suffix separates any two prefixes
in a family with 96 independent eight-bit indices, though their
first 128 A4 codes are all zero. Eight late adjustment coordinates
suffice in the most demanding case. A program retaining 96 bytes
matches the boundary information on this restricted family.

The activations are constructed. The smallest certified margins
are tiny even relative to the distance between scale choices.
Use the proof to identify the relevant state. Real data must
decide if the target is worth approximating.

## Activation transfer

The [paired replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/65eea9e47f6f53610ce9276dd6bea2a72e3f4e18/reports/statistics/2026-12-25-activation-transfer/README.md) matches 100 inputs, 36 ConvNeXt V2
MLP layers and 5,394,900 group positions across original and W8
weights. At a local A4 tolerance of 1/4 the coarse count changes
by 459 while 464,511 positions switch. The A6 rule at 1/16 changes
the winner on input 25 with W8. Both single changes and their
additive prediction retain the original winner. Uniform A6 also
fails there without any width switch. The [four paths](results.md#activation-effects-with-quantized-weights)
explain what can be inferred from these endpoints.

All cases reconstruct operands before FP32 execution. No inference
time, population accuracy or isolated internal scale error follows.

## Projection feeder

[Serialized operands and calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/0f1fe8eb63ecbb0cfe9bb77b7f4960a9b3cf92de/reports/statistics/2026-12-25-projection-feed/README.md) bind both
[FP4 layouts](#e2m1-storage) to all 368 post-GLU input requests
per panel on the same 56 reconstructed packages. Under one
64-byte encoded line per slot, separate weights and 256-byte
decoded input delivery, fixed storage needs at least 71 startup
slots without reuse. Seven protected lines reduce this to 15.
The sequential schedule starts after 17. Their last issues
are at 3327 and 3329 slots respectively. The [prefix law](results.md#reuse-and-the-projection-deadline)
explains the change.

Timing here concerns a modeled port. The two schedules need
different scratch and decoding service. The test verifies
operand equality under the FP4 contract without measuring
accuracy against the original generator or device latency.

## E2M1 storage

[Independent records](https://github.com/Vokerlee/tensor-inference-experiments/blob/f7852f69ec444c7c247294dfac7f46041d66f12c/reports/statistics/2026-12-25-e2m1-record/README.md) and [sequential regions](https://github.com/Vokerlee/tensor-inference-experiments/blob/3196f3d42b54f9467e9fd751862a5f7593900051/reports/statistics/2026-12-25-e2m1-stream/README.md)
use the same 56 SANA GLUMBConv archives. With 20,160 records,
the two orders require at least 8,972 and 8,163 extensions under
the adjacent-header scheme. A causal scale stream fits **all 56**
regions in either order, even allowing the archived uncertainty
in the original block maxima. The worst upper bound is 3,495
scale bits per 4,200 available. A full-preview static center
also fits every reconstruction.

The [layout theorem](results.md#scale-storage-and-access) gives
one-frame lookahead for sequential access, or up to five line
reads using a directory in the same capacity. These are deductions
from length bounds. Neither layout has a measured latency. The
storage result preserves already quantized values. No SDXL
activation distribution or BF16 accuracy claim follows.

## Group release and external memory

Applying the [release bound](results.md#early-group-release)
to the [same segment](#residual-regeneration) with 64 MiB retained
at the cuts gives more than 6.45 extra planes without backing.
Eliminating all repeated direct products needs at least 576 MiB
per direction at BF16 and FP32 partials. Allow one extra plane and
the floors are 352 MiB read and 320 MiB written. These are derived
necessary conditions, without any port or latency measurement.

## Residual regeneration

[Archived trace, masks and placements](https://github.com/Vokerlee/tensor-inference-experiments/blob/73aa3f1d94d831fb504b25e9538b61238051a1fe/reports/statistics/2026-12-25-barrier-regeneration/README.md) bind
[the regeneration law](results.md#regeneration-across-residual-blocks)
to two SDXL residual pairs plus readout. With a separate 64 MiB
persistent budget the optimum whole-vector schedule costs 12,328,944
intermediate site evaluations. Keeping the latest layer instead
costs 12,590,065. The one-pass count is 4,194,304. Changing placement
alone addresses a small part of the gap. A fourth-barrier offer of
half-width records at depth three saves only 1023 evaluations and
adds 260,100 source reads. No such exact format is assumed to exist.

The small check enumerates arbitrary placements at every depth.
Trace edges establish the two direct paths. Simultaneous group
release, workspace and read prices are execution assumptions.
The counts exclude latent regeneration, common initialization,
temporary capacity and hardware timing.

## Trained terminal test

[Protocol, certificates and audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/416ef470505734d12fbbae13c9719b7193c522b5/reports/statistics/2026-12-25-trained-rgb/README.md) test the
[contrast condition](results.md#trained-terminal-contrast) on
the archived SDXL suffix with four trained parameter arrays.
At the first-half cut the frozen comparison is 25,165,824 bits.
The verified lower bound is 27,103,440 for BF16 output with
a depth-11 FP32 sum and 25,539,780 at depth up to 1152.
A clipped byte output, fixed background or equal-variance
probes alone did not settle the same budget.

The suffix receives constructed words. Equivalence of the final
tensor is required. Reachability from a latent, perceptual fidelity,
specific GPU semantics and performance are separate questions.

## Late group certificate

[Final RGB and replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7604593d9dcdd5bfe1c87b934dae311eb137ce92/reports/statistics/2026-12-25-late-group-replay/README.md) tests the
[whole-vector bound](results.md#whole-vector-replay) on the last
three operators of the SDXL trace. Constructed BF16 coefficients
make the neutral contribution constant and separate selected signs
by 157/512 at the final output. No extra sign reader is assumed.
A 31-bank code holds 1984 KiB. At 128 B per reread it transfers
2048 KiB versus 2178 KiB for the compressed spill. At 192 B
per reread the spill wins. The archive establishes the topology,
not trained reachability or device latency.

## Scale and window check

[BF16 reconstructions and lower witnesses](https://github.com/Vokerlee/tensor-inference-experiments/blob/b5e6d3b8d72553ccfcb2fc43b33c73dd747a17bc/reports/statistics/2026-12-24-window-scale/README.md) check
[the one-direction result](results.md#scale-metadata-at-fixed-error).
With right endpoint gain 17/16 and absolute radius 1/16, the
minimum alphabet sizes are 74, 76 and 94 for no label, sign and
outer magnitude. The radius is a mathematical breakpoint. It is
not inferred from a trained task. A shared mode per lane pair fits
64 bits, including the mode. Hidden independent modes need more.
The proof prices legal inputs and the packet. It does not measure
the time to form, transfer or decode a packed result.

The [selection theorem](results.md#scale-selection-and-the-return-slot)
uses the same nominal labels but adds a raw endpoint and a local
accuracy requirement. Its policy bounds and schedule are derived
analytically. The earlier finite check does not test that policy
on a model.

## Window label check

[Full output sets and packing](https://github.com/Vokerlee/tensor-inference-experiments/blob/de291203c2d30cb4a1a69ecd6904ca5537aef1bd/reports/statistics/2026-12-24-window-consumers/README.md) check
[the count and the packet construction](results.md#activation-labels-and-window-responses).
Across 15882 partitions at three window lengths, the extrema match.
On four levels and two length-three sums the count is 58 without a
side reader, 76 with a sign flag, 90 with an outer-magnitude flag
and 112 if either flag may be requested after release. All 256
integer inputs agree between direct evaluation and Winograd.
The split packing check covers all low and high fields. It tests a
finite numerical interface. The trained activation distribution,
cost of initial quantization and frequency of binding deadlines
are separate questions.

## All dialogues on small interfaces

[Full-table oracle and broadcast check](https://github.com/Vokerlee/tensor-inference-experiments/blob/7a6ba88caa443d85734630eea9e05f7f30936c78/reports/statistics/2026-12-24-request-capacity/README.md) challenge the
[combined service test](results.md#one-test-for-early-and-late-service).
The oracle allows either party to send a packet and explores all
partitions recursively. Across 96 interface and deadline pairs it
agrees on the maximum residual support. The count of 17208 subsets
includes repeated subsets under different constraints. In the
separate binary broadcast, 65535 possible request groups exclude
a four-bit request-first plan. Starting at the producer achieves
four rather than five bits. This is finite proof scrutiny. It
provides no independent estimate on a deployed model.

## The actual residual reader

In the [archived SANA forward method](https://github.com/Vokerlee/tensor-inference-experiments/blob/ef2398768ec81cd76d57b72875851c53ff1bfd73/reports/statistics/2026-12-02-sana-causal-projection-risk/sana-projection-capture-20261202/installed_sana_transformer.py#L276-L289),
the gate scales the feed-forward output before addition. The block
returns the new residual. No independent old-code query follows that
addition in the method. The [branch-bit example](results.md#early-bits-for-late-arithmetic)
therefore cannot motivate a retained copy here. Earlier
[extra-reader controls](#a-quantitative-rejection-test) remain
conditional on their stated extra reader.

For a result fitting one packet, a serialized request followed by
a necessary reply cannot improve isolated transfer. The
[interactive comparison](results.md#when-to-request-a-result) also
treats a separate family of selective consumers. The eight-panel
example is a model of link occupancy. No such mask distribution
or independence of skip and projection is inferred from SANA.

## Short volume products

[Retained windows and formal calendars](https://github.com/Vokerlee/tensor-inference-experiments/blob/ef2398768ec81cd76d57b72875851c53ff1bfd73/reports/statistics/2026-12-24-folded-volume/README.md) check
[the change of inverse graph](results.md#reassociating-the-receiver).
After [static certification](#trained-filter-control) of trained weights,
activation range still allows 1810 of 2048 positions to skip a digit.
Preparation reveals the length before any issue. There is no need
for a lookahead device. All 262144 outputs match direct integer
evaluation on the same window codes. The repeated mask needs
52960 issue and programming frames against at least 55296 service
frames for direct updates. Two extra banks require 512 KiB, separate
ports and routing. The sample comes from one capture. Common codes
across overlaps and a complete network schedule remain open.

## Result slot control

[Calendar, prefix game and counterexamples](https://github.com/Vokerlee/tensor-inference-experiments/blob/d8d9b1ef2f85c3136afc8656863f851a91b4304f/reports/statistics/2026-12-24-result-credit-information/README.md) check
[the path and slot results](results.md#when-storage-replaces-prior-knowledge).
The tests cover 18396 unlimited flag instances and 49968 finite
calendars. For six pairs with three later options and depth eight,
the common informed deadline is 361 ticks. The best uninformed
guarantee is 364. An additional slot permits 358. The fixture
fixes issue order and the time when each flag is available. If all
activations are prepared and labelled before commitment, the
information obstruction need not exist.

## Trained filter control

[Fixed-bank audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/731a6d6b4cd19dd887e083fd0b6d4cc6454211e1/reports/statistics/2026-12-24-ltx-static-return/README.md) ·
[Column theorem](results.md#graph-sharing-and-exceptional-returns)

The selected LTX decoder call 033 has 256 input channels and
1024 outputs. The coefficient digest matches the archived capture.
After symmetric INT8 rounding per output filter, all 8192 central
columns pass the simpler absolute-sum test. Its maximum is 1973088
against 16777216. No adaptive split can save a protective issue.
The odd-sum test would have removed false alarms but finds none here.

Use the static two-digit path under this arithmetic contract.
The largest central transformed magnitude is 1476, so exact delivery
of the weights still matters. These results do not test model
accuracy or a hardware implementation. This was the selected
eight-group geometry, not an independent sample of layers.

## Binary32 return budget

[The joint warning proof](results.md#graph-sharing-and-exceptional-returns)
adds a numerical interface to the [staged integer plan](#volume-return-path).
A naive protection of eight planes consumes 32768 extra issue
frames in the 512-tile, eight-group calculation. With one bit,
four reductions over high digits during preparation can reduce
that charge to 16384 frames, leaving 9264 frames before the free
direct floor. With three bits the remaining margin is 21552.
The result is a budget for exposed observation and conversion
costs. It assumes exact operand delivery including 13-bit weights.
No speed or frequency of warnings is measured. First discharge
every column that is already safe from a bound on its weights.
The exact odd-sum test in the proof removes false alarms from the
norm bound. The [capture manifest](https://github.com/Vokerlee/tensor-inference-experiments/blob/65ba5f6193c902950e84bf4797f92dd4e0f4ad83/reports/statistics/2026-12-02-ltx-native-convolution-captures/README.md)
omits full weights. The [trained filter control](#trained-filter-control)
checks the separate pinned tensor. The protective issue budgets
above concern constructed inputs and filters only.

## Interleaved returns

[Frame checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/65ba5f6193c902950e84bf4797f92dd4e0f4ad83/reports/statistics/2026-12-24-interleaved-volume-return/README.md) attain the
[two-context bound](results.md#when-the-compiler-absorbs-the-burst).
Each schedule serves 110592 distinct writes in the shifted return
calendar for 81920 issue and load frames. The 128 KiB contiguous
control reduces to 36 or 48 KiB. No queue remains after the last
service interval. The event check uses a common code. The split
extension is analytical and assumes ready operands.

## Layout choice

[Cover and packing certificates](https://github.com/Vokerlee/tensor-inference-experiments/blob/d8af3111ef1de8b65c483412802c8b574e520281/reports/statistics/2026-12-24-window-layout-menu/README.md) check the
[layout bound](results.md#information-for-the-accumulator).
Seven proper cube representatives suffice for the majority search.
Thirteen layouts cover all majorities. Spatial coordinates cover
the rest and are forced when all labels differ. An integer
implementation needs five arithmetic templates with selectable
wiring. Row scaling avoids extra guard bits for the supplied
32-bit contract. The 128-byte majority lookup does not include
label comparisons, routes, decoder or control storage.

## Volume return path

[Explicit inverse and finite calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/c7885221634f80c505049052eb2535c82ce8e0eb/reports/statistics/2026-12-24-volume-return-layout/README.md) verify the
[four-destination bound](results.md#a-four-destination-inverse).
Of the 11 candidates passing the earlier screen, only the one with
eight output groups beats the direct floor in the staged comparison.
At 256 inputs, 1024 outputs and 512 complete tiles, two weight
contexts give 822608 modeled frames versus 848256 dense direct issues.
At 256 outputs the same plan loses, 279524 against 212064.
The 128 KiB queue control needs a return route but can match the
sustained rate. The alternative coordinates remove this queue and
add a decoder. The eight-group reservation reaches 63.5 MiB.
These comparisons exclude the odd tail and measured network quality.

## Narrow filtering

[Integer and shape checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/a14c22a207e00355184dd271c38a1d8316449f74/reports/statistics/2026-12-24-narrow-filtering/README.md) verify the
[digit construction](results.md#exact-filtering-at-a-fixed-operand-width)
on 48 synthetic reductions. Transfer uses two LTX shape manifests
from one clip. With a 256-byte activation path and 128 blocking
frames per 32 KiB of prepared weights, the all-narrow variant
loses its issue advantage in all 90 calls. Wide weights survive
an additional vector screen on 11 calls. For 512 complete tiles of
256 channels the floor is 98304 against 109488 direct. Establish
a viable schedule before interpreting this as a latency saving.

## Window code check

[Direct coefficients and transformed outputs](https://github.com/Vokerlee/tensor-inference-experiments/blob/b6df2f8392a3f4dc9c165616201a466e76c2a566/reports/statistics/2026-12-24-window-code-transform/README.md) match the
[product law](results.md#minimal-filtering-under-different-window-codes)
on 1250 conditional exponent grids. Replay uses 32 archived spatial
groups from LTX and SANA with synthetic filters, at two widths.
At INT8 only one group had mixed steps. The saved eight products
beyond full grids are smaller than the 67 extra issues for narrow
digits. At INT4 exactness against the specified codes coexists
with about 54 percent relative error against the wide receiver.
These results motivate a width guarantee rather than a dedicated
mask unit based on these inputs.

## Causal placement

[Tree and coverage checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/58ebe691a8a424ee9ce5bf870fc3e3f7ed35907f/reports/statistics/2026-12-24-causal-store-roles/README.md) compare the
[causal compiler](results.md#causal-storage-after-a-graph-branch)
with physical placement on 1120 generated trees. All 100949 entry
checks and 51202 selected actions agree. Separately, both extreme
demands fit from one placement while no placement serves the full
range in 1222 of 45906 split problems. These counts do not estimate
frequency on actual networks. Use the reachable demands of the graph.

## Activation packets

[Three early GRN calls](https://github.com/Vokerlee/tensor-inference-experiments/blob/4121acaf0572fad34cd176a0ae008e0b8d8ea05f/reports/statistics/2026-12-24-grn-overlap-packets/README.md) check a
[capacity prediction](results.md#which-activation-bytes-determine-capacity)
without any further loss relative to the stipulated INT8 inputs.
All 28,224 packets and the three projected outputs match. The
preset order needs 1, 10 and 13 sector changes against 55 dense.
A different expansion order would require 0, 12 and 0, selected
retrospectively. A fixed extra 64 KiB also covers these observations
with the codec. Neither the order nor the observations certify the
next image. No device latency or end-task score was measured.

## Physical store assignments

[Slot enumeration](https://github.com/Vokerlee/tensor-inference-experiments/blob/96807e05e503056e91877f2d38d7cd17d5e1f8e1/reports/statistics/2026-12-24-temporal-store-roles/README.md) agrees with the [five-cut rule](results.md#five-cuts-for-a-local-memory-interface)
on 368,941 wiring checks and 400 common-device problems. A shared
controller can reject every wiring admitted with independent
service. For a saturated transition that replaces k private inputs
by k sums while at least k other records remain live, each empty-slot
switch saves one copy. If the two use the same command credit, the
transition still needs at least k credits. To beat that requirement
the implementation needs independent service, a wider command or
a different graph order. The counts apply to the model only.

## Two-instant check

[Direct enumeration](https://github.com/Vokerlee/tensor-inference-experiments/blob/cb07b0d953efbaa070c779f4ef5dd0bba5c8304f/reports/statistics/2026-12-24-two-cut-roles/README.md) agrees with the [assignment theorem](results.md#two-instants-and-both-copy-directions)
in 6,088,006 comparisons including unequal sizes and nonmonotone loads.
In the exhaustive part 15,887 feasible cases need both directions.
At the first archived projection, one return lowers movement from
161,920 to 30,360 bytes at equal simultaneous peak. Alternating the
last two expansion and first two contraction panels lowers the fixed
no-copy payload to 2,408,448 bytes. The latter is a storage result.
Repeated selections have to be charged before comparing speed.

## Resident return

The [one-return proof](results.md#weight-residency-as-an-alternative)
changes the [expansion decision](#expansion-budget). Charging another
32 KiB of the same budget for resident weights leaves room for a
fixed-store plan. Split the middle expansion panel after row 2,124,
finish the last panel, then return to the middle panel. Two early
weight programs can hide 234 copies. If the return costs fewer than
55 blocking frames this beats the proposed sequential sector change.
Without the second early program the one-return plan loses. More
returns or parallel sector configuration remain separate alternatives.
This comparison uses assumed service and storage prices throughout.

## Expansion budget

The [two-cut calculation](results.md#two-cuts-of-an-expansion)
uses the first [archived shape](#finite-projection). Add the producer
and a pinned residual. Use dense 96-lane inputs, sums and residuals.
An eight-bit vector with a scale uses 130 bytes. In an illustrative
one-context design with 2 KiB changes, the same deadline needs 41
units of 64 KiB with switching or 43 with any fixed split. These
are rounded payload minima under the stated ports and timing.
A 94-byte record could reopen static placement at the smaller budget.
No task accuracy, physical timing or area is inferred. In the BF16
case the direct raw placement already removes the capacity gap.

## Empty sectors after expansion

[Two cuts](results.md#two-cuts-of-an-expansion) distinguish a
vector route from a programmable bank role. Both machines may put
the final expansion panel in space released by the input. If that
panel is narrower, a contiguous suffix can remain empty. Assign
only those empty sectors to partial sums after the last input read.
The compiler records the last input use, suffix length and copies
that can overlap reprogramming. Changing the roles of occupied
sectors is forbidden.

[The proposed budget](#expansion-budget) should be
rejected if a narrower admissible representation, larger ordinary
store or extra overlap reaches the same deadline for less cost.
An independent transfer lane and an extra weight context are concrete
controls. The calculation does not price their physical implementation.

## Finite projection

[One statistic](results.md#one-global-dependency) can leave a complete
image waiting. [The finite test](results.md#finite-service-after-a-reduction)
then predicts what happens as wide partials open. On the first archived
GRN shape, the [panel report](https://github.com/Vokerlee/tensor-inference-experiments/blob/6a172c53f3e3397cc59be38f5ff6c4a04eeffe39/reports/statistics/2026-12-24-panel-release/README.md) recovers the predicted 10,432,
10,048 and 9,664 service frames at 37, 39 and 49 result banks. With
free weight changes the three times coincide. Small instances use
independent event search. The full schedules use named-record replay.
Only the dimensions transfer from the model. A fixed split already
attains the service floor if the producer can place a readable suffix.
No gain over that producer or a device measurement follows.

## What the evidence can support

The question is whether changing the information available at the last
irreversible action changes a feasible execution at matched output quality.
The [deadline result](results.md#commitment-and-fallback) separates
deciding, keeping the wide path executable and retaining every original
operand. Its exact threshold uses a constructed independent error budget.
The measured inputs below do not establish that budget model for a network.

| Proposed inference | Strongest check in the linked sequence | What remains unresolved |
|---|---|---|
| Distinct value projections need independent refinement packets | [LTX and SANA](results.md#shared-conditioning) share a caption across blocks. In the LTX text path its source rules out arbitrary full-row refinement planes. | Can the reader afford to regenerate the values or retain the tables within the available time and storage? |
| A gated residual needs a hidden branch bit | The [SANA block](https://github.com/Vokerlee/tensor-inference-experiments/blob/e2837e39a86b239eade8d4021a7a1c86c316a339/reports/statistics/2026-12-02-sana-causal-projection-risk/sana-projection-capture-20261202/installed_sana_transformer.py) computes the gate before the projection. The [schedule analysis](results.md#recomputable-data) prices a different constraint. | Which releases and free service slots does the actual projection see? [Two times alone](results.md#final-completion) can hide contention. |
| A better observer can save time | On [ConvNeXt](#matrix-decisions) even free perfect eligibility leaves 282 modeled ticks unchanged at issue gap one. The gap-eight result depends on an imposed service constraint. | Identify the dependency, contention or capacity limit that creates an opportunity in the target schedule. |
| A signal cheap to compute can select a valid route | In the [LTX comparisons](#convolution) each fitted family makes at least one invalid selection. One separate raw pass already costs more than the available margin on the call analyzed below. | Test a signal available on the existing path, with its latency, against the same admissibility condition. |
| The input order must be dynamic | On [SANA](#panel-order) one fixed panel matches the observed gate-first choice. | Find a held workload where the correct order changes with information available before the first differing issue. |
| A memory advantage transfers | In the [shared activation comparison](#shared-activations) each frozen policy passes all queries in one of eight held cohorts per loss. | Test a frozen rule on independent inputs. Per-cohort optimization gives a ceiling. |
| Faster packet reads mean faster inference | The [access comparison](#representation-and-access) starts with prepared packets. | Include production, overlap, fallback and retirement in a common timeline. |

The [route evidence binding replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ae4b1c3b5001f05e64f0945c03b472103a6dffd4/reports/statistics/2026-12-20-route-evidence-binding/README.md)
checks the prerequisites of the earlier selector. The tested
native LTX word match requires the correct source and rounding
recipe. SDXL fixture evidence cannot authorize a native route,
even when the modeled calendar fits. In the archived P/V prefix,
a 32 B record fits the capacity, but an occupied preparation
link delivers it at tick 162 for a decision due at 161.
An independent one-beat delivery preserves the 734/739
accept/refusal pair. The SANA control adds a read of the old
skip, rather than of its replacement at the same address.
After reoptimizing the tested bank layouts, the extra reader
removes the previous simultaneous 5,632 B and 32-tick result.
These tests make the evidence and reservation prerequisites
explicit. They add no demonstrated speedup over the earlier
fully verified witnesses.

The [shared original capture comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/1e6bcf85346f9e06bd35aff9237e7f61abdb0738/reports/statistics/2026-12-20-shared-original-capture/README.md)
uses the compulsory original read to save a value for a later reader.
With the panel declared in advance, four of six SANA cases recover
32 ticks and 5,632 B without a separate SRAM read. When one of
three panels can be named only after those addresses are overwritten,
raw snapshots alone require 768 B against the 512 B staging queue.
The ConvNeXt transfer keeps the exact gradient operand while
tapping the FC2 argument stream. A charged latch removes 15,360 B
of argument rereads and advances the wide-result case by 96 model
ticks. At narrow result service the fastest route ties the paid
reread even after removing more bytes. This makes the benefit
conditional on destination capacity, source identity before capture,
and service on the critical path. The extra SANA reader is a
controlled change and the ConvNeXt result is a calendar.

The [undisclosed SANA reader replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/33d0f88b143f7dfaa0c54163775b1863a6f316e3/reports/statistics/2026-12-20-sana-late-reader-prefix/README.md)
compares common prefixes with individually known late readers at
the same release tick. The individually known cases need up to 34
ticks at 5,632 B under the original row deadlines. No common prefix
for all three requests reaches disclosure under that budget. A bit
that separates panel 0 from panels 8 or 17 restores the 34-tick
contract on one fixed bank layout when it arrives by tick nine.
The exact request arrives at tick 23. This matches the oracle's
worst completion while preserving both original row deadlines and
all BF16 values. It gives a deadline for the hint within the
controlled branch fixture. The real source of such a hint remains
open.

The [SANA bank-local reassignment replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/1a0494a55f73baf9c1a8d5a26b6bf9a495dbdb92/reports/statistics/2026-12-20-sana-reusable-address-pool/README.md)
keeps the original skip for a late reader and writes the new
residual to a different free word on the same bank. At 5,632 B
it attains 32 ticks for the last panel, using an address released
by a previous drain. With a one-tick allowance for the added read
it retains one such case. Capture instead wins on an earlier
panel under that same tighter deadline. Requiring service on the
release tick rules out 32 ticks even with disjoint allocation in
these cases. The next reader's own service deadline can therefore
change which exact address plan is useful.

The [paired SANA reader-calendar comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/537bdcd36a9a3aed7dcce98b337cff4cfe160025/reports/statistics/2026-12-21-sana-reader-calendar-commitment/README.md)
keeps the added reader's identity fixed and changes its ready tick.
The finite command search separates per-history deadline feasibility
from the ability to share an address map and prefix. Eleven of twelve
paired contracts fail in at least one history even with advance
knowledge and separate layouts. For the remaining pair, a fixed
capture and service at tick 23 satisfies both reader windows and
finishes the cohort at tick 32 within 5,888 B. A zero- or one-tick
notification opens no additional pair. Together with the undisclosed
reader experiment, this isolates a case in which an early identity
hint changes feasibility and a ready-time variation which a fixed
reservation already handles. The ready cycles are controlled model
inputs.

The [residual-conditioned retention test](https://github.com/Vokerlee/tensor-inference-experiments/blob/4f461c26e618c7b83e4d66c267454b6fa0be41ce/reports/statistics/2026-12-20-residual-conditioned-retention/README.md)
encodes an exact correction to the new residual instead of saving
the original skip alone. It reduces aligned bytes relative to the
standalone reversible codec on both SANA and LTX. In the archived
SANA prefix, the three possible originals still need 576–672 B
even with the residual available and separately aligned correction
records. The 512 B staging limit is already exceeded before
charging pending output. Subtracting the update gives smaller
records only if that exact update already has a live allocation.
The resulting optimistic staging peak is 704–800 B. Charging the
update brings back the independent codec as the cheaper choice.
The evidence distinguishes improved compression from a change in
the feasible memory allocation at the actual graph cut.

### A quantitative rejection test

The [operator 25 fold](#convolution) admits four of eight regions with
the raw score. The fixed im2col schedule takes 20,840 model ticks and
the selected routes take 19,664 before observer cost. The available
margin is 1,176 ticks. Reading the 73,728-byte patch for each of the
eight decisions through an additional serialized 256-byte path costs
$8\times288=2{,}304$ ticks. Even with free arithmetic this version
loses 1,128 ticks. With the same decisions and prices, at least
1,129 ticks of that service must be avoided or hidden for a strict win.
This calculation excludes a full separate serial read on that call.
It does not exclude fused observation. The invalid choices on other
calls are a separate accuracy problem.

The [deadline screen](https://github.com/Vokerlee/tensor-inference-experiments/blob/1bc895f9238d1b99611b774557e9e21064de06ee/reports/statistics/2026-12-20-graph-deadline-screen/README.md)
uses precedence windows, compulsory live bytes and mandatory
port work to rule out candidates before scheduling. Exact
enumeration of a separate fork fixture finds 56 infeasible
configurations. The frozen rule excludes 52 and preserves all
16 feasible cases. In the four unresolved infeasible cases,
two operands must coexist at the start of the multiply even
though absolute time windows fail to force that overlap. A
task-relative capacity test catches those four in a follow-up
on the same fixture. The archived 12 KiB Winograd case
illustrates a remaining limit: the first compulsory frame fits,
while later scheduled releases make that candidate infeasible.

The [GRN capacity transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/306d38d67f467ed3cc9e7c6cf94651f42cfdfab6/reports/statistics/2026-12-20-grn-relative-capacity/README.md)
uses the same task-relative check on a raw GRN/FC2 route with a
shared reciprocal and one normalized-row lease. The first
normalization requires 48,384 B of raw inputs and a 768 B
destination. With 24 ticks of slack the absolute bound drops to
48,384 B while the relative bound stays at 49,152 B. The guarded
raw dispatcher completes at 49,152 B and stalls at 49,151 B
after admitting all inputs. At 48,960 B this excludes raw while
three archived early-projection traces fit in the slower-ingress
profile. The extra 768 B requires the fixed first-issue dependency.
Dropping that edge from the relaxed graph leaves the 48,384 B
lower bound and makes the extra exclusion unavailable.

The [compulsory-intake bound](https://github.com/Vokerlee/tensor-inference-experiments/blob/e23c12bbce16bcad296be3f8eb4eb75e5c58cfc2/reports/statistics/2026-12-20-ingress-release-screen/README.md)
tightens the Winograd comparison using compulsory arrivals and
reader completion under a relaxed service budget. At 128 B/tick
for reads and staggered intake, any schedule needs at least
12,800 B at tick 2,048. The archived feasible peak matches this
bound. A separate exact fork case shows that feasible states at
all individual intakes can require incompatible progress
histories. Requiring monotonic completed prefixes across cuts
detects that conflict without specifying exact operation starts.

The [SiLU physical-format comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/51b86c0b1672a5ac3f6473b16d6900a153ef8ecc/reports/statistics/2026-12-20-ltx-silu-order-format/README.md)
uses BF16 convolution rows, three declared affine receivers, and
the same absolute receiver budget as the earlier numerical test.
At 1,536 B and a 32-tick arrival gap, a causal rule reserving room
for the raw suffix admits 253 of 320 rows for the entire family.
The exact layouts need at least 1,760 B even after all conversions.
At an eight-tick gap, service alone forces at least 1,728 B for
the observed narrow route. A wider transfer transaction also
eliminates the packet advantage. This isolates a useful capacity
condition and an input timing exclusion before a more expensive
numerical decision. The arrivals and affine family are controlled
inputs and do not give native timing.

The [native SiLU holdout](https://github.com/Vokerlee/tensor-inference-experiments/blob/16bd7b1bb1ba8a09b754563f40bf8fe45825d80a/reports/statistics/2026-12-20-ltx-native-silu-order/README.md)
replays two decoder cuts with original timestep-zero modulation.
One follows a convolution and the other a residual sum. The
BF16 reference matches 327,680 captured values. At 1,536 B the
frozen adaptive rule admits 308 of 320 rows and exact fits none.
A fixed E4M3 mask with wide first and last panels fits all 320
at 390 model ticks per row. The same mask selected at lower
resolution covers both higher-resolution cuts on the same clip.
Static low precision therefore explains the tested capacity
opportunity. A case for runtime observation requires variation
that defeats a fixed policy under the same error and service
requirements.

The [connected LTX convolution replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/bae4b15fb05838a0e93d08a773b0816e7d0db22e/reports/statistics/2026-12-20-ltx-silu-conv-precision-transfer/README.md)
checks that mask after the next N128 projection, with all source
sites and their actual overlapping windows. Passing the SiLU
contract no longer determines admissibility. At 1,536 B, all
16,384 fixed masks fail the joint contract on each 256-resolution
cut, including the relative convolution allowance of 1/256.
Retrospective fixed masks can recover feasibility at 1,600 and
1,632 B respectively. Different fixed masks pass at 128 and
still miss some held rows. The FP64-reduced convolution reference
is checked against the native capture and has a measurable native
rounding discrepancy. This is a joint capacity and accuracy
counterexample for the tested mask family and model contract.

The [position-dependent LTX replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/96c469ace26b4ba9e60ba606792cb62a17a73782/reports/statistics/2026-12-20-ltx-spatial-precision-masks/README.md)
checks whether known coordinates recover 1,536 B while each
activation keeps the same representation for all overlapping
windows. Separate temporal masks recover this point on the
256-resolution convolution cut. The tested coordinate partitions
leave the residual cut infeasible. A full-field offline selector
produces a verified per-site witness at 1,536 B and 394 modeled
ticks on both cuts, including the mask line and its service. An
enlarged fixed plan at 1,664 B takes 388 ticks. This gives a
capacity target for a causal policy and makes the extra information
that the offline witness uses an explicit open requirement.

The [pre-write LTX observer](https://github.com/Vokerlee/tensor-inference-experiments/blob/11f817bd042c8f2e901de6c615e59c3f9cbdb3bc/reports/statistics/2026-12-20-ltx-causal-mask-observer/README.md)
uses only the current panel's rounding error, with or without a
compiled multiplier based on outgoing convolution weights. The
weighted policy stays within 1,504 B and 393 model ticks but
violates the receiver allowance on six and four of 128 sites
in the two held cuts. Granting free observation or fitting the
threshold retrospectively leaves these violations. The same
seven-mask menu admits an offline witness on the convolution
cut at the same footprint and time. This locates an information
gap for that pre-write score without a remaining service penalty
in the tested calendar.


The [static stencil-table replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/65d3541d1a1140c5f345a98126684cbf49249bdb/reports/statistics/2026-12-20-ltx-stencil-precision-table/README.md)
uses 18 classes of outgoing tap sets to choose precision before
activation arrival. At 256, fitting on the full field gives
a 1,504 B and 392-tick fixed-length table for both receivers,
including the table and lookup. This is cheaper than the
previously archived per-site witness. The same geometry
classes appear at 128 and 256, so the 128 table can be used
unchanged. Fixed lengths transfer the 1,504 B peak and the 392
ticks but leave four and three convolution tolerance failures
on the two held cuts. The result identifies a static alternative
when representative field data are available. It separates
predictable geometry and representation size from numerical
generalization through the next matrix receiver.

The [late exact panel repair replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b9273b518a3a6107dc310bc51456d27966ea191/reports/statistics/2026-12-20-ltx-late-panel-repair/README.md)
freezes those transferred masks and grants the repair procedure
advance knowledge of failed outputs. On both cuts at least two
narrowed panels must be restored to touch every failing output.
Restoring all implicated panels recovers the captured contract.
A dedicated one-panel shadow already requires 1,760 B against a
1,504 B target and a 1,664 B passing static control. A full-panel
external retrieve needs at least 512 B of reads, or 16 link
service ticks at 32 B/tick, before checking availability, writes
and overlap. This separates available format masks from the cost
of retaining data for a late correction. The two cuts do not
supply independent activation captures.

The [LTX panel certificate replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/6c82222478bb41e9303af36985337d9d78488fe8/reports/statistics/2026-12-20-ltx-panel-error-certificate/README.md)
holds the format menu, capacities and schedule fixed. At 1,664 B
the held cuts have 38 and 16 exact feasible masks. A weights-only
bound using all pair overlaps certifies zero even before output
rounding. The independent sum of actual panel response norms
already passes the same pre-round limit for all candidates.
The BF16 cast removes 358 and 363 otherwise passing masks. The
test separates the price of discarding response direction from
finite rounding at the receiver. Neither weights-only grouping
nor measured cancellation supplies a deployable choice in these
cuts.

The [shared-line replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/39ab02dd4a64dfadcbedd46e161d6edddb8cf3c1/reports/statistics/2026-12-20-ltx-silu-coalesced-lines/README.md)
permits coalescing while keeping the same 256-byte transactions
and nonlinear tolerance. At 1,536 B and a 32-tick arrival gap,
all 320 rows fit with a destination line that also assembles
records. A separate 256 B assembler gives eight causal
admissions and changes feasibility on two of four exhaustively
searched rows. The other two have a better exact schedule than
the separate-assembler rule finds. Exact coalesced packets
require 1,792 B before transient storage. With faster ingress,
even optimal merging of the first two converted records cannot
fit the stated arena. The design decision concerns whether
the line can be written and kept in the same reservation,
with a separate cost for the numerical checks.

### What would connect a bound to a device decision?

For one fixed operation and downstream output, specify the original
and candidate arithmetic, shared tensors, admissible future values,
decision deadline, retained payload and right to replay. Identify a
resource threshold at which the two schedules are predicted to differ.
A lower bound can rule a schedule out. A proposed implementation needs
an upper bound with an actual update, live storage and service cost.

Freeze the prediction, comparator and threshold before evaluating new
inputs. Use both the best eligible fixed mode and software control
under the same budget. Report rejected inputs, unsafe admissions and
the final task metric as well as operator error. A model tick can
support a claim about a stated model. Device time and energy each
need their own evidence. A negative result is informative when the
test distinguishes lack of information from lack of useful work to save.

## Matrix decisions

**A storage condition before timing.** At [18 complete GRN projections](https://github.com/Vokerlee/tensor-inference-experiments/tree/e2837e39a86b239eade8d4021a7a1c86c316a339/reports/statistics/2026-12-22-grn-precision-crossover),
two early blocks escape the predicted input exclusion. In 16 others,
the [ideal bound](results.md#correction-budget) rules out INT4 with
two 16-bit factors and BF16 exception rows under the INT8 payload
and local error limits. Moving the factors after the projection leaves
five cases open. This comparison shares a single image and assumes
the original gain has already been disclosed. It does not evaluate
a causal controller or task quality.

[Commitment and fallback](results.md#commitment-and-fallback) distinguishes
feasibility at a deadline, the cost of the decision and the cost of
retaining its wide alternative. The independent budget stream in that
proof is a constructed case. The ConvNeXt capture below tests a different
receiver and does not verify that theorem.

[Safe coverage](../notes/supporting/safe-admission-coverage.pdf) asks how
often the cheaper action can be certified. [Decision timing](../notes/supporting/late-choice-and-layout-information.pdf)
separates that choice from the earlier storage decision.

- [Projection tests](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-weight-aligned-pilot-cut/README.md) supply a way to select observation coordinates.
- [ConvNeXt FC2](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-19-convnext-late-admission/README.md) uses that selection with E4M3 and an imposed RMS receiver. Among 47 disjoint rows from the same capture at tolerance 1/128, 45 pass the exact test and the four-coordinate bound certifies zero.
- [Changing the issue gap](../code/README.md#1-would-a-better-precision-decision-save-time) separates two failures. At one tick the schedule leaves no saving even for perfect knowledge. At eight ticks the tested bound misses a modeled opportunity. Neither demonstrates a hardware speedup.

## Representation and access

[Future quantization](../notes/supporting/quantization-query-compatible-storage.pdf)
requires a stored representation to support a later request. The
[Wan packet experiment](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-19-wan-reversible-packets/README.md)
keeps access to original BF16 data. The [Wan and LTX follow-up](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-19-fused-retained-narrow-access/README.md)
improves the packed control by eliminating a full temporary. Both return
the same narrow symbols. This isolates reading prepared packets. ConvNeXt
above adds the separate question of whether to use the narrow operation.

## Temporal projection

[Protocol](https://github.com/Vokerlee/tensor-inference-experiments/blob/0b0388ea1bcdc997403877d3bb07f013122ca79d/data/ltx-temporal-admission-20261223/README.md)
· [Reproducible comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/67a6480403e7b5fe3c23faed40f0a1feae77a5e3/reports/statistics/2026-12-23-ltx-temporal-admission/README.md)
· [Finite pass](results.md#projection-service)

For the two LTX decoder windows, repeated boundary frames share the same
scale. Four temporal products serve both outputs. Their integer answers
match 40,960 values of direct 3D convolution. In all 160 spatial windows
the first frame already supplied the final dyadic step. The two
resolutions come from the same clip.

For both primary cuts, an ordinary causal fine prediction needs 94,336
modeled ticks with a return at every K panel and 35,264 with retention.
The paired path with retention takes 35,552. Compared with serial
evaluation of both candidates it saves 384 ticks, yet it loses 288 to
predicting just one. No explicit optimization of the two projections
can recover a benefit from a correction that the trace never needs.
Measurements of native step changes, bank service and publication times
are outside this experiment.

## Convolution

[Convolution mapping](../notes/supporting/winograd-im2col-hardware-comparison.pdf)
and [buffer lifetimes](../notes/supporting/dual-budget-and-spill.pdf)
give two distinct checks.

| Question | Sequence | Interpretation |
|---|---|---|
| Can the input wait? | [LTX decision timing](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-ltx-decision-source-cut/README.md) → [input observations](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-ltx-before-gemm-observers/README.md) | A later choice can cross a capacity limit. Across held operators each tested score family also admits an invalid Winograd region. |
| What was lost when the input was encoded? | [Overlapping windows](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-convolution-overlap/README.md) → [equal codes](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-overlap-rounding-support/README.md) → [access deadlines](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-overlap-address-deadline/README.md) | The Wan sequence studies ambiguity and access to original addresses. [Paired observations](../notes/supporting/paired-code-observations.pdf) explains why both representations must refer to the same decision. |

The [Wan last-reader calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b55a487cc0b40f868fb1ab5cd72ddb32f588549/reports/statistics/2026-12-20-wan-window-reader-calendar/README.md)
uses the two overlapping temporal tiles. The first frame has one
reader in either lowering. Direct convolution can process its first
contribution before the next frame is ready. The Winograd plane needs
a third-frame operand, imposing a 14,848 B raw-history floor at
intake. At 12 KiB, 32 B/tick reads and a 640-tick intake pitch, an exact
static direct calendar needs 6,656 B and ends in 3,510 model ticks.
Winograd requires backing or a change to the source contract.
The early-release rule depends on the other inputs of the final
reader, as well as that reader's identity and issue resources.

The [joint Wan frame placement replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/1a6785248fcb979da6cd31b4eb286ce6ff315fa4/reports/statistics/2026-12-20-wan-joint-frame-window/README.md)
gives each candidate layout its best legal reader order.
On three more compressible spans, at 16 KiB, a connected
three-frame change reduces modeled time from 5,146–5,148 to
4,592 ticks. Single-frame and paired changes leave the slower
schedule in place. The useful triple has both kinds of links:
one pair shares a reader and another shares an intake at which
both remain live. A contiguous address assignment fits the
faster route at the same capacity. The layout uses the captured
packed sizes.

The [Wan observation-deadline replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ac4f699c75ccb29f74ca25e38ff6e6ba95a03b4f/reports/statistics/2026-12-20-wan-frame-observation-deadline/README.md)
checks when the choice must be made. A first-frame exponent-range
bound dispatches one of two compiled command sequences with fixed
addresses. Four held spans from the same archive setup reach the
per-span reference finish with 18 modeled observer ticks.
At 16 KiB, the three more compressible spans finish at 4,592
ticks versus 5,146–5,148 for the best common fixed placement,
which is allowed optimal per-span retiming. In the 16 KiB model
the first pack can wait until the second full frame, preserving
the faster schedule. The same wait defeats the selected 12 KiB
placement. A controlled suffix substitution at identical first
observation causes the chosen 16 KiB command sequence to fail.
Even immediate disclosure of the remaining sizes at failure
leaves a 372-tick logical recovery penalty. An earlier shared
state preserves both logical finishes when granted the suffix at
the first differing intake. This supplies a target for conservative
dispatch and a counterexample to treating the first-frame bound
as a certificate for later frames.

The [two-frame check](https://github.com/Vokerlee/tensor-inference-experiments/blob/c2842ae88f52cf3f33c699788c9139ada2bed678/reports/statistics/2026-12-20-wan-second-frame-guard/README.md)
compiles both recipes against the same landing addresses. Splitting
the 18 observation ticks across two arrivals preserves 4,592 ticks.
Charging all 18 after the second arrival misses the next intake.
This follows from the required service for both packs on that
interval. The first changed suffix is detected using the second
observation. A suffix with both observed frames unchanged still
causes a 102-tick optimistic recovery penalty. Address reallocation
gives a 4,600-tick certificate conditional on explicit bounds for
the future packed extents. At the raw-size corner for unobserved
frames the logical search yields 5,154 ticks, and physical placement
of that witness remains unresolved. The implementable decision
depends on port slack and bounds on live storage in addition to
availability of an observation.

The [Wan common-prefix work bound](https://github.com/Vokerlee/tensor-inference-experiments/blob/4aac262d902043a19515238e1ad5d9e5876719dd/reports/statistics/2026-12-20-wan-prefix-work-bound/README.md)
checks which early states can sustain both ideal suffix deadlines.
On the three-equal-frame pair at 12 KiB, total work admits 97 of
135 shared states. If the next mandatory raw landing cannot fit,
the remaining reads of that frame must pay backing service. This
cuts the count to 34 and preserves all 14 states with exact logical
continuations. At 16 KiB the same check cuts 19 to 11, including
all 3 exact logical witnesses. Intake windows alone gave the same
counts as total work. The result transfers the early screening
decision from attention packet identities to lossless frame
placement, with distinct model-specific necessary conditions.
It tests prunability at matched arithmetic and fixed deadlines.
Physical address feasibility and an implementable suffix observer
are separate requirements.

The [common physical prefix replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/8727d48c5a2dda9a12a888541f0f3ede5e8cbdb4/reports/statistics/2026-12-20-wan-common-physical-prefix/README.md)
checks concrete addresses on a representative pair of continuations
for each common logical state. At 12 KiB, all 19 tested states
have an addressed pair and the optimum common fixed mode loses
at most two ticks against the two independent goals. At 16 KiB
the three-frame pair has two physical witnesses meeting 4,592
and 4,868 ticks. The best common fixed mode takes 4,868 on both
inputs. The witnesses require optimistic suffix disclosure.
For the two-frame pair at 16 KiB the selected paths disagree
on the first intake after that disclosure, so those paths
require knowing which continuation applies before the frame
is placed. A physical prefix alone establishes neither the
service cost nor the arrival time of an implementable observer.

The [paid after-intake replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/234170d5f8dcc4886ae87b37c094a5fda187e3ac/reports/statistics/2026-12-20-wan-after-intake/README.md)
requires one common addressed landing and pays the observation
before the two traces diverge. At 16 KiB with two common frames,
the sole state that can beat the fixed-mode lower bound still
requires different raw and backed landings. An observation after
either landing therefore arrives too late. In the case with
three common frames, a common raw landing leaves a verified
18-tick observation window and preserves both the 4,592- and
4,868-tick targets. The existing exponent summary distinguishes
the two differing captured frames at its fixed threshold. This
supports the chosen binary branch for that pair. Applying it
to other inputs requires a bound on the remaining representations
or a fully paid fallback when they differ from the selected recipe.

The [frozen-recipe replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/d913797c5fa9a0ca7c20f3ed4ca006f2a9eb24aa/reports/statistics/2026-12-20-wan-fixed-late-recipes/README.md)
removes uncertainty in the last two frames from this comparison.
Neither recipe packs those frames, so increasing their sizes to
the raw ceiling preserves both finishes. The actual constraint
is earlier: a conservative 3,104 B bound on the fourth packed
frame exceeds the fast branch's feasible extent. On three dense
captures the common program rejects before the fourth observation,
at the second pack. Switching to no-new-pack execution there
has a 5,224-tick logical lower bound against 5,180–5,194 for the
common static modes. The verified evacuation costs 7,589 ticks.
Two held compressible captures retain the 4,592-tick gain.
The evidence supports a conditional fast recipe and identifies
the earlier extent guarantee it needs to participate in a
protected policy.

The [staged fourth-frame replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7bc9dd3f2237fe54570a0103972cad07e061b9a9/reports/statistics/2026-12-20-wan-staged-admission/README.md)
tests whether the mandatory-backing bound motivates a different
intake design. With the same paced producer, gradual allocation
saves 3,072 B at the first portion in the winning 16 KiB
schedule. The shared-peak, backing traffic and both final times
stay unchanged. A continuous burst finishes 138 ticks sooner
on both suffixes. At 12 KiB, the three intake policies have the
same best common logical finish pair, 3,445 and 3,450 ticks.
The winning common plan already clears space for the fourth
frame by spilling an older frame. The 80-tick gaps cannot
execute the remaining whole-plane reads whose minimum modeled
duration is 90 ticks. Reduced admission occupancy here gives
no scheduling gain without an eligible reader that can retire
its operand in time.

The [subframe replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7329297d78bef6e9f6f92e6c71873a45a713abb4/reports/statistics/2026-12-20-wan-subframe-last-read/README.md)
checks whether finer producer landing can free an input before the
whole frame arrives. With paced intake and 128 B/tick local reads,
it changes the exact raw capacity floor from 6,656 to 4,096 B for
direct convolution and from 15,872 to 12,800 B for Winograd. Those
calendars charge the extra FP32 transfers. A continuous raw burst
has no gap on the serial service and gives neither reduction.
The 12 KiB Winograd case stays infeasible even with free feedback.
At 16 KiB, the earlier continuous burst finishes before either paced
path when its producer is available. The ConvNeXt retention result
therefore transfers as a conditional liveness criterion. A smaller
landing helps when both a complete matching operand and service
for its last reader are available before the next admission.

The [concrete-address replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9e007de655121e06b6edb611ba39c9431492dd77/reports/statistics/2026-12-20-wan-subframe-addresses/README.md)
checks that the minimum logical calendars can allocate contiguous
raw portions and ordered intermediate results. At paced intake
with split dispatch, direct convolution needs one source slot.
For Winograd a six-slot cyclic layout encounters an intake at
tick 1,280 before the previous source's required reader can
finish at tick 1,361 or later. A seven-slot ring matches the
best compile-assigned raw slots, at 13,312 B under fixed
separate pools. Sharing the raw and result space realizes
12,800 B at the same 3,554-tick completion. In the tested
lowerings the benefit comes from placing different classes
of values in the same address range when their lifetimes
permit it. More flexible selection of raw slots does not
improve the fixed-pool comparison.

The [final physical capture in Wan](https://github.com/Vokerlee/tensor-inference-experiments/blob/565e9b9db2ef1b30956be643d398928c78451e4a/reports/statistics/2026-12-20-wan-last-capture-release/README.md)
checks whether moving a source's last read ahead of dispatch
completion reduces the live reservation. The first captured
Winograd portion in the counterexample has two other readers.
A different paced portion retires before the next write, and
the modeled 12.5 KiB reservation and both deadlines still tie
the original. Under continuous writes the 14.25 KiB stripe
feed matches the original 3,394-tick finish after relaxing
the first output by one tick. Charging a full input burst
makes the tested caps infeasible, and the uncharged diagnostic
does not reach 14 KiB. This bounds the direct-capture transfer:
shorter lifetimes at individual reads may leave the maximum
live set unchanged when the remaining readers and operand
staging are counted.

The [ingress and read-port replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/984808b5cc4e97ece765f7133640c8f9a99f42de/reports/statistics/2026-12-20-wan-port-readiness/README.md)
keeps the continuous producer and enables overlap of the activation read
with ingress. Overlap of arithmetic and result service alone leaves both
full-frame and partial schedules unchanged. With independent read access and
partial dispatch the direct model improves from 3,408 to 3,372 ticks, and
Winograd from 3,458 to 3,394. The exact Winograd arena floor changes from
15.5 to 14 KiB. Direct keeps a 6.5 KiB floor. With paced ingress, the
independent read port adds no benefit in the tested budget. This transfers
the first-K128 finding from weight readiness in SANA to activation
readiness in two convolution mappings, with a different required operand
and a distinct limiting resource. A bank or port proposal needs both a
matching predecessor prefix and read service before the next admission.
Physical bank placement and the cost of supporting concurrent access
remain open.

The [striped single-port replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/3166c2a886f1651ccb6497ab15289afa547fddbb/reports/statistics/2026-12-20-wan-striped-ingress/README.md)
constructs the overlapping service with four single-port groups and
a charged gather queue. Direct reaches the 3,372-tick independent-read
finish with 128 B of queue. Winograd requires 256 B to reach 3,394
ticks and fit in 14.25 KiB including that queue. A 128 B queue
improves Winograd latency but increases the minimum capacity
relative to the full-conflict control. The separate read path
retains a feasibility advantage at 14 KiB. For this calendar, the
synchronization granularity and burst pattern determine how much
storage the banking alternative needs. The replay models admissible
service with explicit groups and readiness and leaves the cost of
their interconnect and whole-layer placement to implementation.

The [Wan write-combining replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/39565d847e44a87bc0c84aeacb6ec8b472d656bf/reports/statistics/2026-12-21-wan-write-coalescing/README.md)
sends two or four successive ingress words to distinct banks on their
last arrival tick. They preserve the original source publication date
and allow full-width reads on the vacated ticks. Continuous direct
reaches both previous queue deadlines in 6,720 B instead of 6,784 B.
Continuous Winograd reaches them in 14,464 B instead of 14,592 B.
Four-word Winograd combining reaches the same total duration as
independent reads while its first output remains 18 modeled ticks
later. The result identifies when a compiler can preserve the
deliverable with input staging and existing single-port banks. It
assumes concurrent delivery to those banks and leaves the cost of
that write path and independent graph validation open.

The [fixed-ingress shared-bank cutoff](https://github.com/Vokerlee/tensor-inference-experiments/blob/f89cf0d5855f49accbfb5e333884a9693daf1085/reports/statistics/2026-12-20-wan-shared-port-cutoff/README.md)
compares the paid queue with a compiler allowed to pause and resume
shared-bank reads at each beat with free progress state. At 14.25 KiB
and 3,394 ticks, the Winograd route still cannot make its first
contraction on the shared bank. Its earliest required portion becomes
ready during continuous writes. By the time the port is available,
fixed write reservations and the first output need at least 15 KiB.
The 256 B striped queue preserves the same capacity and deadline.
The direct shared-bank control meets its own 6.5 KiB and 3,408-tick
contract. This distinguishes release during mandatory service from
simple ability to resume a transfer on the same bank. The numerical
reference is fixed separately for each lowering.

The [bank conflict placement check](https://github.com/Vokerlee/tensor-inference-experiments/blob/c7d2a911223c1931f7169fea97abbf15fc913e9b/reports/statistics/2026-12-20-wan-conflict-placement/README.md)
uses read/write overlap to construct address conflicts for
the frozen independent-port calendars. A triangle among the
three portions of one frame rules out two static domains for
the continuous 3,394-tick Winograd calendar. Three domains
preserve that timing with 14.5 KiB, the exact floor when input
and workspace reservations are separate for this calendar.
The four-group striped gather already reaches the same time
at 14.25 KiB by sharing the arena. This narrows the architecture
choice to the cost of the bank routing and workspace sharing.
The triangle does not constrain a different dispatch order or
word-level placement.

The [full LTX decoder bank transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/23c7b35b11af63162c89e749844a73f30c3f330c/reports/statistics/2026-12-20-ltx-decoder-bank-transfer/README.md)
checks the same service premise across 45 convolutions and 20
residual blocks. Full-width ingress occupies all eight modeled
single-port groups, so the Wan gather queue has no read credit
during the burst. Eleven calls with 1,024 input channels must
evacuate 88 KiB per patch before overwrite or increase ring depth.
A deadline witness needs concurrent read service from up to
four of the eight groups in a tick. The actual spatial path
fits 512-channel patches because it reads three input frames,
whereas the paired-frame fixture reads four. Adjacent-layer
issue, cold weight and vector-work inventories distinguish a
credible local decoder application from its as-yet unknown
end-to-end timing impact.


The [LTX bridge and cold-weight replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/d2bbb34fe97a646378f8df1c4ebf04c00005bca3/reports/statistics/2026-12-20-ltx-bridge-rhs-prefetch/README.md)
checks shared and separate RHS prefetch during the paid
normalization bridge. Neither option improves any of the tested
calendars, even with source transform arithmetic free. Changing
argument capacity instead crosses a cold-weight reuse boundary.
For continuous 256-pixel ingress at 256 B/tick, the
1,543,040-byte layout supports two batches per convolution and
finishes in 2,917,000 ticks. Just below that reservation the
checked static menu needs three batches and 3,993,056 ticks.
The underlying change is a full additional weight pass in each
convolution. The byte threshold is specific to the modeled layout
and needs physical allocation rounding.

The [exact ingress storage replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9e0001c84394a9178d298c2ddbe0ba4e2dfa28f5/reports/statistics/2026-12-20-ltx-exact-ingress-fifo/README.md)
checks that boundary at the same 1.25 MiB. Omitting whole stripes
known to be zero from their coordinates restores the two-batch
calendar, from 3,998,516 to 2,917,000 modeled ticks, without
changing the BF16 input words. The circular reservation is
576,672 B with separate read and write service, a descriptor
lane and one tick each for encoding and decoding. At three ticks
in each direction the padded allocation exceeds the budget by
32 B. Exact exponent packets leave more capacity on the two
archived operands but only save a further 1,040 ticks. The
practical design decision is to prioritize geometry and the
weight-reuse boundary before investing in a data-dependent
codec. The result establishes a local service-model application
for this convolution pair.

The [first upsampling block replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/993721b3c74596bbcfb9fb9c8a108b6b340129fc/reports/statistics/2026-12-20-ltx-ingress-geometry-transfer/README.md)
applies the same rule to a 16 × 16 spatial grid with interior
patches and searches all contiguous raster batch partitions in
the fixed direct-capture family. At 1.25 MiB, the plan changes
from eight to seven cold passes per convolution and takes
4,039,296 instead of 4,295,552 ticks. At 2 MiB, both plans need
five passes because of the separate result arena. The time
difference falls to 0.17%. The geometry rule can be reused
across these two stencil layouts, but what matters for timing
is which memory reservation bounds the reusable cohort.

The [joint placement replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2920defe09642b2cee51fa71819956698df98cd8/reports/statistics/2026-12-20-ltx-ingress-result-cut/README.md)
compares both limits at the same two 2 MiB arenas. At least
12 patches must fit together to attain four passes. Even with
a free result allocation, the descriptor-based FIFO leaves
the argument arena 4,192 B short. Regenerating padding decisions
from counters removes the descriptor allocation. Relocating
213,248 B of the BF16 residual to backing pays 3,332 modeled
transfer ticks and releases the required result capacity.
Together the changes yield four passes per layer and 3,268,660
ticks, against 3,514,304 for the raw plan. Each change alone
leaves five passes. The equality of the modeled result reservation
and its capacity makes staging and allocation granularity part of
the design condition.

The [physical result layout replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/666f1c1f757287dd28e2c6a4a104ba509c89c010/reports/statistics/2026-12-20-ltx-physical-result-layout/README.md)
uses each retired transform-domain patch as the output range of
the next inverse patch. With 4 KiB aligned regions and a separate
4 KiB result queue it retains the full residual and still uses
four cold passes per convolution. The pair finishes in 3,265,684
model ticks, against 3,269,044 for aligned four-pass residual
relocation and 3,516,124 for the aligned raw control. The address
audit leaves 140 KiB in result SRAM and 3.5 KiB in the argument
arena. With separate arenas the raw input still requires five
passes. The witness assumes the declared patch barrier and fixed
separate FIFO read and write service.

The [result-memory lease for raw ingress](https://github.com/Vokerlee/tensor-inference-experiments/blob/980814c14f176272c4790182bce13eb796f3637c/reports/statistics/2026-12-20-ltx-result-fifo-lease/README.md)
assigns the extra FIFO stripes to an inverse destination that
is empty during ingress, then drains the lease before its first
write. Both 2 MiB budgets still apply. The verified plane-major
calendar preserves four raw passes per convolution and finishes
the pair in 3,372,784 ticks. The faster K-major order hits a
result-port conflict under the same assignment. The existing
geometric FIFO remains the stronger protected static route. The
experiment uses an actual input-buffer client and identifies both
its port needs and the address-release interval. It leaves the
routing cost between SRAMs as an implementation condition.

The [connected spatial pair replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/be85bbbb9695b00e5299abeca4799a54a2f26ada/reports/statistics/2026-12-20-ltx-spatial-pair-service/README.md)
prices two SFC46 convolutions, their intervening vector path, residual
storage and cold RHS prefetch together. A 1,024-channel temporal tap
contains complete K256 blocks with independent source transforms
and scales. Pausing after each tap allows the first complete block
to reach preparation 205 modeled ticks earlier than letting the
full burst proceed with four-group reads. At 256 with cold weights,
the tap-paced pair takes 841,360 ticks, against 842,180 with
concurrent reads and 843,718 with a deeper ring. The stronger
ordinary static schedule also wins with the free-RHS control.
The decision therefore depends on which first operand the matrix
consumes and whether the producer can pause. The architecture
conclusion is specific to the fixed tap mapping and modeled
transform service. The comparison includes no device or decoder
timing.

The [LTX bank-window selection replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c25bac50da740f71e714230678d7c118c293c9fb/reports/statistics/2026-12-20-ltx-bank-window-choice/README.md)
uses the first required K256 operand and the upcoming overwrite
deadlines to choose a shorter static pause. A 72-tick pause provides
enough slots for the first group considered alone. Before the
next write deadline, at least 73 stripes require the same 72
slots. A 144-tick pause avoids that conflict and matches all
four best pair times previously obtained with a 288-tick pause
at the same arithmetic and bank resources. It finishes the
producer writes 224 ticks earlier, with the same full copy time.
The rule uses only known source windows and identifies a static
choice. The results are tests on one block at two resolutions.

The [direct LTX ring capture](https://github.com/Vokerlee/tensor-inference-experiments/blob/6af2989f75017b753dd5b824d0878bdeebcff76d/reports/statistics/2026-12-20-ltx-direct-ring-capture/README.md)
sends a complete K256 group from the existing banks to a
charged preparer buffer. The compiled pauses keep raw source
addresses until that read and remove the copied intermediate
array. With 1.25 MiB of configured argument space the 256
record retains the 7 + 1 patch batches and meets both output
deadlines of the best 2 MiB static plan. The 128 record misses
its original final deadline by 42 ticks at that cap, and meets
it at 1.75 MiB. On the bigger pair, the copy work removed is
3.375 MiB in each direction. This gives a capacity tradeoff for
the modeled cold-weight pair with stallable ingress and the
original independent argument service. It does not establish
the same tradeoff under a fixed producer cadence.

The [priced ingress for direct capture](https://github.com/Vokerlee/tensor-inference-experiments/blob/bdbebe7fdfdfed4f72625acd8ef1a95138dd13e7/reports/statistics/2026-12-20-ltx-nonstallable-ingress/README.md)
keeps the continuous 256 B/tick burst within each batch and counts
bank operations, a separate FIFO, and both output deadlines. At
seven patches the 288-row ring needs at least 737,280 B of FIFO.
The whole argument floor is 1,900,896 B. A deeper 512-row ring
lowers the FIFO floor and raises the argument floor. At 1.25 MiB
the best priced direct witness on the 256 record uses two patches
per batch and finishes in 849,048 ticks, 240 ahead of the best
same-budget concurrent copy witness. It misses the original
two deadlines by 3,844 and 7,688 ticks. The comparison covers
both archived resolutions and also tests a slower cadence.
The measured advantage from displaced raw copies stays small when
incoming stripes have to wait for the same banks. Together with
the [Wan capture result](https://github.com/Vokerlee/tensor-inference-experiments/blob/565e9b9db2ef1b30956be643d398928c78451e4a/reports/statistics/2026-12-20-wan-last-capture-release/README.md) this motivates checking
pending writes and all last readers in the same reservation.
The new bound is specific to continuous intake within a batch,
full-stripe single-port access, and the original transform interface.

The [consumer-group forwarding replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/1ec3cd667717c2a580ea37f622baf842b07e7dbe/reports/statistics/2026-12-20-consumer-group-forwarding/README.md)
sends each LTX stripe to its single transform group. It bypasses
both the raw ring and the input queue. At seven patches even
free capture leaves 1,492,992 B of raw stripes queued for the
serial preparer, beyond the 1.25 MiB argument cap before encoded
storage. A charged two-patch schedule beats concurrent copy by
312 ticks at 256 pixels and 1.25 MiB, while missing both original
deadlines. Leasing the group through preparation adds one group
slot and removes one equally large destination. On the related
Wan graph, only six of 18 source portions have a single reader.
In Winograd, 4,608 B of those eligible portions can still be
waiting for another input of their own consumer. The cases
distinguish eligibility to forward a stripe from the storage
occupied before the receiving operation consumes it.

A [nonstallable LTX replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9a54f3256263481b7daa234c38e6b402dcea26a3/reports/statistics/2026-12-20-ltx-nonstallable-source/README.md)
fixes producer arrivals and compares read orders on the same banks.
Giving the first complete K256 operand an additional deadline advances
its preparation by 280 modeled ticks. The minimum 352 concurrent
stripe reads preserve the pair time achieved with 431. Two resolutions
and both RHS-service profiles gain 560–4,480 pair ticks against the
old order on that hardware. The advantage over a stallable static
plan stays below 0.16%. At cold 256-resolution, the pair's total
argument reservation is the same with a 512-row or an 864-row ring.
This separates the reader deadline, the amount of concurrent bank
work and the downstream reservation when comparing hardware variants.

The [compulsory graph-cut replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/8d855815c1dd6749fad4539c6ff24c573d03edac/reports/statistics/2026-12-20-compulsory-graph-cuts/README.md)
uses that retirement obligation to constrain shared-port work.
It recovers the 6,656 B and 4,096 B exact minimum capacities
for the paced direct routes. With paced Winograd portions it
gives 12,288 B against a 12,800 B feasible minimum, leaving
the 12 KiB decision to the scheduler. The same port rule
with a demanded QKV output excludes 9 of 10 SANA candidates
at the 650,000-tick first-tile deadline working against an
already feasible exact final time. This supports a compiler
screen ahead of schedule construction, with separate
capacity and deadline failure witnesses.

The [joint deadline and physical-prefix replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/1d7271ee07eb2de61b87c8e07ab559eaa85dd783/reports/statistics/2026-12-20-contract-address-windows/README.md)
checks whether coupling changes the preliminary compiler decision.
Propagating last-reader dependencies into port windows adds no
exclusions on the archived SANA and SDXL cuts. On one attention
P/V case the common prefix excludes 18 of 22 candidates, versus
3 with separate checks. Some early preparations must complete
to protect the fallback deadline, yet the two branches require
different physical packets before the paid observation. A second
P/V case adds no exclusions. This identifies where a compiler can
skip constructing a candidate schedule and where it still needs
the scheduler.

The [retained-value separator replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/e8f750fc0c9556ee791a1d3cf5311639236c360d/reports/statistics/2026-12-20-wan-launch-liveness/README.md)
closes the Wan split gap at a single intake. After forced
source reads, two FP32 vectors must still cross paths to the
unfinished inverse, even if those paths have already advanced
to different operations. Accounting for that state raises the
screen to 12,800 B, the exact capacity of the witnessed plan.
Neither ignoring launch capacity nor granting free feedback
makes 12 KiB feasible. The same separator on explicit objects
raises the earlier storage lower bound for 113 of 352
independent affine and convolution deadlines. This leaves a
clear choice for architecture work: change the states carried
to the late reader or fund the extra persistent storage.

The [Wan competing-service replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/03b343e6b4b5656577e39c78f0deadc8ae297683/reports/statistics/2026-12-20-wan-intake-competitor/README.md)
holds input times fixed and moves a 48-tick reservation.
Before the critical intake it raises the exact capacity at
unchanged deadlines from 4,096 to 5,632 B for split direct
and from 12,800 to 14,336 B for split Winograd. The same
reservation after the final input instead adds 48 ticks to
completion. Across 60 queries, the necessary tests and a
frozen static replay resolve 53. Seven tight targets still
require exact scheduling. The late case exceeds a time
bound even though the retained-value floor stays unchanged.


The [resumable-grant experiment](https://github.com/Vokerlee/tensor-inference-experiments/blob/4368f1b92a43f1f50ae4003a42b2dafc8e6c9542/reports/statistics/2026-12-20-wan-bounded-grants/README.md)
gives the compiler the same known service window and optimizes
the order jointly with native dispatches. For temporal Winograd,
splitting one request across a mandatory intake restores the
original 12,800 B at both output deadlines, against 14,336 B
with the best contiguous grant. It retains that benefit through
eight setup ticks per 24 payload ticks. Direct convolution and
a request that can finish after the final receiver gain no
capacity. A resumable transfer is a concrete design option
when the graph needs the live addresses released around the
intake. The modeled win assumes ready weights and one serial
service timeline, with no price for storing paused transfer state.


The [matched gather and grant replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
uses one write lane for foreground ingress and competing
writes. All variants allow later arithmetic to overlap a
write after the source reads finish. With paced Winograd this
lets one contiguous grant preserve the 12,800 B witness and
both deadlines. The earlier serial model forbids that overlap.
With an uninterrupted request, two gather beats still keep
continuous Winograd at 3,394 ticks and a 14,592 B peak. One
gather beat keeps paced direct at 3,532 ticks and 4,224 B,
against 5,632 B for the shared full-conflict witness. Splitting
the grant adds no timing or capacity benefit in these four
comparisons. The results constrain when an SRAM proposal
needs bank-level overlap and when compute already hides a
competing write.

The [Wan intake and phase-information audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/eb77278fae00fdfa974400d8939d2a65499e4627/reports/statistics/2026-12-20-wan-intake-information/README.md)
separates the seven tight failures. Four fail at one compulsory
intake even with free feedback and unconstrained launch storage.
The remaining three need an extra 512 B during a launch, with
charged feedback unchanged. At the verified common capacities,
one fixed-time schedule meets the common deadlines. A signal
at the start of the competing job suffices to retain the tighter
per-phase deadlines for both lowerings. The tested advance
notices add no benefit to these targets.

The [Wan deferred-write replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/d4f4ce3391d600a18d7bde6c8bbfaf0bf5e05ee9/reports/statistics/2026-12-20-wan-launch-overwrite/README.md)
assigns the extra result word to a raw source address after its
last reader. It saves 512 B in the three launch-limited cases
and preserves the 256 B/tick port profile's first and final
deadlines. The concrete write starts 12 ticks after the last
read in direct convolution and 42 ticks after it in Winograd.
With narrower feedback the same capacity saving holds against
the wider arena at matched bandwidth. Both schedules finish
later. The four compulsory intake failures remain even with
deferred allocation.

The [one-state Wan replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/b904da044fe78ff053eec692a7b5744a2183772b/reports/statistics/2026-12-20-wan-inverse-shared-state/README.md)
changes that representation. Seeding the late plane with the
inverse prefix and accumulating its signed contributions needs
one FP32 state. It matches the original ordered inverse
bit for bit on the captured quantized inputs. Two FP16 states
also fit after pricing their conversions. At 12 KiB the
merged path takes 3,548 ticks and the paired path 3,554,
against 3,532 for direct at the same intake. Only five of the
twelve INT8-input windows meet both wide-direct quality
limits for any tested Winograd representation. The storage
benefit applies when retaining the Winograd route is itself
admissible and useful.

The [shared-line replay across matrix readers](https://github.com/Vokerlee/tensor-inference-experiments/blob/87cd6f31346dc4c3c2934b7baa9a392f57b85ba8/reports/statistics/2026-12-20-wan-shared-line-readers/README.md)
transfers the LTX exact-line placement to the two overlapping
temporal windows. Raw direct matches the best packed time at
lower peak capacity. At 12 KiB, the exact static backing plan
fits Winograd in all six histories. No tested packed layout
fits on the modeled serial service, even with paced packet
admission and no full raw landing allocation. Compression
reduces stored bytes, but a common line still waits for each
reader and packing shares the admission service. The result
sets a boundary for this placement rule on this graph and
port model.

The [Wan feedback-readout replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/3eb1cd8c1a7f9f3d50630bad92a286457e4ad526/reports/statistics/2026-12-20-wan-feedback-readout-bound/README.md)
uses an already scheduled FP32 partial as an early observation.
Neither the row-norm nor the componentwise suffix bound admits
narrow feedback on a captured case covered by its declared cap.
The future-aware oracle finds BF16 acceptable at both tested
boundaries. On the fixed calendar an earlier narrow word
changes no completion time and a later one saves at most one
tick even with free conversion. The peak stays at 4,096 B.
Here the window that hides suffix information and the fixed
intake limiting throughput each independently block the tested
optimization.

The [reader-arbitration replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7b6fcd23db37eb7bc561041eb940d56dde77ba8d/reports/statistics/2026-12-20-ready-release-arbitration/README.md)
separates consumer notification from bypassing a blocked command.
In a constructed handoff, the last-reader rule fits both histories
in two slots when the notification arrives before matrix issue.
If the notification is hidden, the history-specific feasible first
actions are disjoint, and the same two-slot calendar cannot be
selected causally for both. In the archived Wan direct-convolution
graph with delayed vector readouts, one fixed bypass priority
attains all seven matched oracle times at the common minimum of
7,168 bytes for each tested profile. The runtime rule has no
remaining timing or capacity gain there. Arrival perturbations
and service are modeled.

The [endpoint projection audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/7920bb53d043374e32fe7c74ff981948542ab1da/reports/statistics/2026-12-20-wan-endpoint-projection/README.md)
tests a different way to release that first frame. Exact endpoint
differences replace one Winograd plane on a common lattice and agree in
the checked FP32 accumulation. This lattice uses future frames to fix
the scale. With independently adaptive plane quantization, six archive
regions admit BF16 neighbors with identical early codes and different
late plane products. Earlier projection reduces backing traffic in one
calendar and still finishes later than the matched direct plan.
Thus observation sufficiency for reproducing a numerical result and
sufficiency for an acceptable decision need separate checks.

The [action-set replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f18f0a308361f867ab0cc9e4f58d448a98c93050/reports/statistics/2026-12-20-wan-endpoint-actions/README.md)
checks 12 captured regions at fixed RMSNorm and temporal contrast limits.
Equal early codes, including variants with matching per-tap signed and
absolute residual sums, can hide a change in the cheapest admissible
matrix issue count. With the raw frame retained, every tested region has
a common plan at the best modeled calendar cost. Releasing the frame
leaves two regions without a common endpoint-only action for each
contract. The calendar uses an inherited direct INT8 cost. A hardware
selector needs a physically attainable advantage under its actual
retention and fallback policy.

The [paid endpoint-path replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/271070a96d324ccbfbed185f456de2858180d83f/reports/statistics/2026-12-20-wan-endpoint-paid-paths/README.md)
compares actual modeled K256 and K128 issue counts, vector format
service and live normalized outputs at a second contrast reader.
With raw retained, the oracle's nine-tick opportunity under free
format work disappears once the serial calendar charges that work.
The endpoint-only timing ambiguity survives in one controlled contrast
region. The backed exact fallback needs a separate prefix schedule.
It meets the slower ingress and misses the first deadline at the
faster ingress. Retained raw with wide direct is the passing faster
static choice at both paid profiles. This distinguishes numerical
action ambiguity from an achievable architectural advantage.

The [Wan E4M3 pre-issue replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c4e17f5571b5ed7ef6b08d2a122aa50a698d7033/reports/statistics/2026-12-20-wan-fp8-precision-frontier/README.md)
checks 542 precision masks on paired normalized outputs and
their temporal difference at a common decoded weight bank.
At warm weights the oracle has 18 of 24 joint-contract wins
with free format work. Charging only preparation leaves a
margin, while charging serialized rescale alone removes it.
At cold weights 22 of 24 oracle wins disappear when the
wide path gets the same compact transfer with free expansion.
A separate check against the original W8 reference finds a
jointly admissible E4M3-weight route in only nine pairs.
The replay bounds the value of an activation selector under
these physical and numerical contracts and isolates partial
scaling and coefficient delivery as prior design decisions.

The [Wan exact-weight correction audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/bdff64bbd36adea110caea796327438a82eb6c85/reports/statistics/2026-12-21-wan-w8-correction-groups/README.md)
applies a weight-only check before selecting the narrow route. Across
three layers all 162 K128 halves require correction to preserve the W8
coefficients, even with arbitrary separate scales per half-column.
With one K256 issue and two dense correction issues per fragment the
hybrid needs 81 issue units per layer, versus 54 for the fixed wide
path. This count grants free format work and transfers. A compiler can
exclude this hybrid from the exact-weight menu when serial dense
matrix service is binding. A route with different issue granularity or
an approximate receiver contract has different admissibility conditions.

The [same-site Wan comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/2a298c789f60e5a710822e0ba56da69346b23128/reports/statistics/2026-12-20-wan-observer-value/README.md)
fixes the layer, temporal index and spatial position across two
captured inputs. At a local limit of 1/256 both inputs can meet
117 ticks, using incompatible suffix masks. The fastest common
mask takes 119 ticks per input. Under all three local and
imposed readout requirements at 1/32, site specialization
takes 2,858 summed ticks while an oracle on the paid observer
calendar takes 2,816. The implemented guards retain none of
that margin. Giving the guard either the exact receiver scale
or its exact error on its own still ties static. This identifies
a joint information deficit at the tested service rates.


The [cache-phase holdout](https://github.com/Vokerlee/tensor-inference-experiments/blob/362b39767adda1a0f55d2cde86e07955769afe3a/reports/statistics/2026-12-20-wan-cache-phase-formats/README.md)
identifies a pre-dispatch descriptor that distinguishes the
original same-site pair. The cached depth is one frame in one
call and two in the other. Across 36 additional sites from
the same calls, a common fixed mask always meets the slower
of the two per-input optimum times, under both tested
contracts. A compiled depth table fits the decision window
and increases held violations relative to the table that
ignores depth. The paid oracle still reduces summed calendar
times by 101 and 105 ticks across 72 cases. Conditioning on
compiler-visible state therefore changes the interpretation
of the original split. It does not provide a reliable
substitute for the missing numerical information.

The [independent same-depth Wan replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9f625cf7a37a99a35d96eef64f1561a13cb38185/reports/statistics/2026-12-21-wan-same-depth-transfer/README.md)
matches vtest and bear at the original layer 14 site at both
cache depths. The eight inherited masks give a common fixed
choice at all four targets defined by the slower paid oracle
under the local and joint contracts. The faster individual
choice still beats the common mask in every pair. This
distinguishes a common-deadline rejection from an individual
latency opportunity on an independent input.

The [Wan horizontal-scale comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/3911c6533c81b7e552323b98a4d5b6ea4eaf9ce3/reports/statistics/2026-12-21-wan-horizontal-scale-bounds/README.md)
uses the same two clips' raw spatial windows to compare early
intervals with exact first-corner Winograd scale buckets.
Signed summaries on eight-channel cohorts certify more
individual scales than one absolute maximum, but give no more
complete early corners. Removing all-zero raw groups leaves
60 of 480 fully certified nonzero corners under every coarse
summary. This is a scale-observation test without native
Winograd accuracy or a ready-time claim.

The [wide-accumulator replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e44fd29129970875ceaab98cb053e8989cfc0ff/reports/statistics/2026-12-20-wan-causal-prefix/README.md)
exports all 128 signed FP32 sums of a completed prefix in the second
temporal output. At the same calendar and with the same refusal,
substituting this state did not change any compared receiver bound or
chosen mask. For the three-way contract the best static takes 2,858
summed ticks. The final-error oracle with static bypass takes 2,816
without the extra prefix and 2,850 at the latest tested export. The
first number isolates the unresolved information at the original gate.
The second shows how waiting for the extra state removes feasible
actions. The practical choice under the tested certificate is the
fixed mask. Another use of the accumulator would need a certificate
that can constrain the error of the unresolved suffix while some
profitable formats remain issuable.

### In-place inverse

The [streamed LTX inverse](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/statistics/2026-12-18-ltx-streamed-inverse-service/README.md)
reserves separate slots for the working pair and the completed pair.
[Pooling](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/statistics/2026-12-18-receiver-credit-ownership/README.md)
changes ownership at fixed capacity. A different question is whether
the completed pair can stay at the working addresses.

For call 1 with eight tiles and dedicated normalization the [release bound](results.md#last-read)
gives at most 26 ticks until the last vertical read and at least 96
until reuse. The eight-tile reservation falls from 36 to 28 KiB.
With unchanged service this lets the 36 KiB calendar fit in 32 KiB.
It predicts at most 29,356 ticks through normalization at pitch one,
one tick per matrix issue and four per returned vector. The archived
32 KiB stream takes 41,720 ticks and direct im2col takes 40,112.

The [independent calendar replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b40cfa373d5c61c9c7d519847c385676c817894/reports/statistics/2026-12-19-inverse-pair-reuse/README.md)
reproduces 29,356 model ticks with a 28 KiB reservation and 178 ticks of
minimum reuse slack. A [separate queue](https://github.com/Vokerlee/tensor-inference-experiments/blob/e1b0d55f1181a067decc6462cf8df430d98b9ba2/reports/statistics/2026-12-19-last-read-static-controls/README.md) needs seven pairs
and 35 KiB of total result storage on that same calendar. The comparison
holds the calendar fixed. When the [bank-service replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2c673451c8ce49faddde54c08b1c9bf75827e8f4/reports/statistics/2026-12-19-ltx-pair-bank-service/README.md)
permits stalling, a four-pair queue fits in 32 KiB and takes 29,468
modeled ticks versus 29,356 with aliasing at 28 KiB. With slower
shared ports the tested queue and alias schedules can tie. The
aliased placement's gain over the retimed queue is mostly capacity.
The bank model accounts for the two working vectors and leaves
other traffic under the original assumptions. Count receiver
staging separately on both routes.
If both can already hold eight tiles, this batch-size argument provides
no reason to expect faster execution.

The [shared-region consumer replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/bcfd4d78b8727c51d64dc8ac2c0f035e2aa03278/reports/statistics/2026-12-20-ltx-composed-reservation/README.md)
adds a controlled two-site residual reader to the same banked
inverse. Under the shared 32 KiB envelope, a retimed four-pair
FIFO can lend addresses between handoffs. At 32 B/tick the queue
streams two halves while aliasing fits the whole strip. Across
16 matched profiles, first add relative to normalization and
extra completion time match between placements. With the add
on the normalization pipeline, seven remaining normalizations
dominate its first result in both designs. Thus the extra
address headroom changes grouping without adding a completion
advantage in this composed calendar. The 112-tick advantage
on split ports was already present in the inverse-only replay.

The [matched region frontier](https://github.com/Vokerlee/tensor-inference-experiments/blob/da3897f7ecd7a7a748c1e743dfa64f21399c0458/reports/statistics/2026-12-20-ltx-region-route-frontier/README.md)
checks whether faster streamed calendars leave room for a useful early
decision. At 36 KiB, complete-source waiting still leaves 2,969 model
ticks across eight captured regions for each of calls 25 and 29. This
requires holding a raw patch of at least 73,728 bytes and grants a free
decision and immediate access to the retained values. Across 80 profiles
the ideal choice never improves per-call worst observed completion. A
fixed route with free fallback routing ties the immediate oracle when
an always-admissible fallback is priced at direct INT8. This assumed
price and the retained-patch floor delimit the architectural opportunity.
The archive provides no matched wide implementation or independent
validation of a position-aware plan.

### Transfer to a common GRN arena

A [finite format decision](https://github.com/Vokerlee/tensor-inference-experiments/blob/e885900abc518327cb3b551ded07754d99c7d9a4/reports/statistics/2026-12-19-format-decision-deadline/README.md) supplies a shared-prefix
counterexample to causal admission and a reversible layout baseline.
Full eligible-set knowledge does not remove a lost operand or pay for
observing it. In the five-row synthetic comparison, a late oracle can
retain most of the benefit of the early oracle with an appropriate fixed
layout. A priced observer can lose to fixed BF16 at the smaller capacity.

In the [GRN/FC2 transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/5526dfe20feebb5a14921cac6433ac92191a60f8/reports/statistics/2026-12-19-grn-common-arena/README.md), the compiled decision counts simultaneous
source, temporary projection, destination and output storage. The former
40 KiB record-quota completions require 41 KiB of total live state.
At 48 KiB the best tested static calendar ties event-by-event memory
admission in six cases. A frozen policy selected on block 0 matches the
best tested static choices on two archived blocks. This supports
compiler scheduling with a complete memory budget within the tested menu.
It provides no gain to attribute to a new controller.

The [charged FC1 replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/8b55ac74b53e95502ad4ac5f88195385a2c0a1a4/reports/statistics/2026-12-20-grn-shared-producer/README.md)
feeds that GRN cut through its preceding matrix and activation stages.
Preparing projections as soon as the prefix is visible delays reciprocal
readiness on the shared engines. Waiting for the last FC1 activation
creates a 73-tick interval of root work. One compact attempt or up to two
certified FP32 pairs fit before the scalar is available. The best
unencoded timing at free context switching is 4,014 versus 4,046 ticks
for raw. Faster roots leave only 19 ticks, so the guard chooses raw.
The dependency on available producer and vector service transfers to a
graph with a global nonlinear statistic. The realized local gain is
under one percent and does not establish a hardware benefit.

The [exact GRN layout replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9c4ed12e3b609d8347e4cadb80675b5954b37b4a/reports/statistics/2026-12-21-grn-lossless-root-barrier/README.md)
uses an exact source representation across the reciprocal barrier.
It transfers the capacity-boundary question from LTX to a
normalization dependency. Keeping adjacent records in the same
lines fits 40 KiB in all three captured blocks. Independently
aligning those records to 32 B leaves a 41,340 B peak. Moving the
first decode into the root interval spends one 768 B row lease
and advances both outputs six modeled ticks. The best exact
raw backing control remains earlier on the first output at both
backing rates. The new route avoids the backing traffic in those
traces. The decision depends on physical line allocation and
when the decoder can spend service. It does not change the
matrix issue count or establish a worst-case compression guarantee.

The [selective exact GRN comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/6f227ef78a02a4b47e50894496e2047a023e53ff/reports/statistics/2026-12-21-grn-selective-packing/README.md)
keeps the first two rows raw and uses the future normalization
destination for early reads. It passes 40 KiB in all three captured
blocks without backing. A raw-size stress input still fits under
the guard with charged spills. The stronger exact raw backing plan
returns first at tick 2,793 at 32 B/tick, versus 2,826 for the
selective layout. An optimistic lower bound from required codec
work exceeds 2,793 on every captured block. The selective plan
finishes earlier at the slower backing rate while preserving
only the capacity and exactness contracts under the stress.

The [GRN service-floor audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/9dcfc2c76217f927ed7e2f0452c1fff7f8e83308/reports/statistics/2026-12-20-grn-root-service-bound/README.md)
checks this decision before scheduling the tail. Preparation and
projection must fit between the last activation and the reciprocal.
The single normalization scratch serializes the remaining row work.
These two conditions predict all 324 tested tail finishes. The tested
prefix plans cannot beat raw by rescheduling only after the actual
denominator time with the same admitted rows. An alternative prefix
that advances that denominator would change the comparison.

The [fixed-format GRN tail comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/4b57187eb7132fbecb4b964063555662b32405a6/reports/statistics/2026-12-20-grn-fixed-format-tail/README.md)
checks whether faster certification or advance format information
changes this service limit. Testing one format instead of six
releases 25 modeled vector ticks inside the 73-tick interval.
It still cannot complete a second compact attempt. The stronger
pre-certified wide schedule reaches 4,014 ticks when it fits.
At the tighter arena or priced switch, one fixed BF16+INT8
attempt matches the mixed oracle at 4,030 across three blocks.
The block-0 INT8+INT8 tie fails its certificate on the held
blocks. The wider tied record preserves the same peak and timing
on block 0 and transfers retrospectively across the three blocks.
This separates the portability of a format contract from its
one-case byte count.

The [aligned GRN record control](https://github.com/Vokerlee/tensor-inference-experiments/blob/e4e567f84733d573ac93be52d44df9298533a2ac/reports/statistics/2026-12-20-grn-aligned-tail/README.md)
charges the common record port. Two wide actions require at least
84 modeled ticks with no switch, exceeding the 73-tick window even
at the larger storage budget. A fixed BF16+INT8 action retains a
16–24 tick gain over raw on the shared port. In-place replacement
saves 512 B relative to the same action with a separate destination
and requires 256 B above the raw route. The mixed menu matches the
best fixed plan. The result ties the capacity opportunity to the
prefix's last read and bounds its timing value under the priced
record service.

The [GRN output-deadline guard](https://github.com/Vokerlee/tensor-inference-experiments/blob/1e5a4dc0d81b2f922eae11d2850b36b905a41880/reports/statistics/2026-12-20-grn-guarded-port-window/README.md)
checks a fixed compact recipe when a known burst already occupies
the shared record port. The reciprocal is an internal readiness
event. A failed certificate skips the compact write, retains the
raw prefix and uses the context switch already paid by projection.
At a 23-tick burst the tested rejection traces preserve both raw
output deadlines, while the successful compact recipe finishes
14 ticks earlier. At 24 ticks an observed rejection misses both
by one tick. The joint test uses the same service and the actual
working arena, with 256 B more storage than the raw plan. It
demonstrates an output-based guard for the fixed dispatch under
an imposed contention profile, with no measured frequency of
that contention or advantage from choosing among multiple formats.

The [cross-graph admission replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/6ca493a8434bfd490f3cb04892042b182b23ba9c/reports/statistics/2026-12-20-graph-admission-transfer/README.md)
uses P/V observation and SDXL refusal as controls and predicts
GRN rejection time from the issue calendar and the root interval.
One INT8+INT8 recipe yields both acceptance and rejection on
different archived blocks. Its guard sees only the declared service
prices and capacity. The priced state and refusal conditions
exclude 32 of 36 configurations. Both held rejection blocks follow
the predicted first and final output times, including the new
root-rate profiles. At 23 ticks of carry-in the accepted case saves
14 modeled ticks while the two rejections preserve the raw deadlines.
At zero carry-in a pre-reciprocal BF16+INT8 plan already matches
acceptance and is faster than rejection. The screen identifies
infeasible attempts before replay. The remaining cases still need
comparison against static placement and format alternatives.

The [GRN late-reader replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/738843fe1dc0137fcc865f828c0ab6ee84d4e848/reports/statistics/2026-12-20-grn-late-reader/README.md)
adds an independent consumer of the original BF16 head after
the first FC2 output. A late port reservation alone keeps the
tested protected schedules eligible. With the original head
resident, compact acceptance instead needs 49,920 B, and an
observed rejection can keep the first output but miss the
final deadline by three ticks. Paying for an early exact
512 B copy to backing preserves the side reader and restores
both paths at the original 49,408 B local cap. The accepted
route saves 14 model ticks, with both rejection deadlines
equal to the raw control. This demonstrates that last-reader
ownership and remaining service constrain separate parts of
the same dispatch decision.

The [decision-time copy comparison](program/ARCHITECTURE.md#when-a-conditional-copy-cannot-preserve-both-branches)
moves capture to certificate completion in that fixture. It keeps
ten modeled ticks of lead on acceptance but needs an extra 256 B
staging beat in the shared arena. A dedicated latch moves that
capacity cost while the rejected path still misses both FC2 deadlines
by four ticks. A resident rejection instead misses the final deadline
by three. The early capture remains the control at the original cap.

The [forwarding comparison](program/ARCHITECTURE.md#when-forwarding-a-paid-read-still-needs-a-queue)
uses the same absolute calendar. Forking exact values as the
producer publishes removes two port beats at unchanged modeled
output times. Forking the existing rejection read on the shared
port has enough time but adds 256 B to peak live storage.
Moving those writes to a separate channel restores the local peak
with the extra service resource accounted separately.

For the LTX comparison against the archived direct route, the modeled
local time falls from 40,112 to 29,356 ticks at 32 KiB. Even under the same
service assumptions, a 10% end-to-end reduction would require this cut to
occupy at least 37.3% of the original critical-path time, with the remaining
time fixed. The critical-path share and physical port schedule are open.


The [exact GLUMBConv halo layout](https://github.com/Vokerlee/tensor-inference-experiments/blob/7337ddcf6f5d6f67d0bb37257907a05ed046c5c3/reports/statistics/2026-12-20-glu-halo-layout/README.md)
applies a last-reader rule to expansion values consumed by adjacent
depthwise stripes. At the 32×32 shape and the same 2 MiB budgets,
partial carry reduces matrix input issues from 678,528 to 664,704
with the same three stripes and more RHS traffic. Full carry reaches
626,688 issues but needs four stripes. Its named general-memory
traffic exceeds the strong finite exact materialization. At 128 B/tick
for DMA, partial carry beats recompute by 2,048 serial-service ticks
with a 512 B/tick argument route. With the route at 256 B/tick it
loses by 2,560 ticks. The address and lifetime checks establish which
rows can be reused. They leave the realized service and downstream
calendar open. The 8×8 shape has no useful boundary in its single
selected stripe.

The [direct halo return replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/07837861472fcceea85e79bd5d9cd8844b75d6d8/reports/statistics/2026-12-20-glu-halo-ports/README.md)
keeps the same named ARG budget and charges the existing argument
bank for the write. It removes 3,072 intermediate RES write beats
and 3,072 copy-read beats. Compared with recompute, direct return
saves 28,132–63,436 modeled ticks at final delivery across the four
bank scenarios. At one ARG bank and two RES banks it delays the
first stripe delivery by 1,536 ticks. If that first deadline is
binding, the recompute control is preferred at that port profile.
With two banks per tier, direct return meets the same first
deadline and saves 32,740 final ticks. The separately priced
full-plane RAW skeleton has faster final service and later first
generation at the final output panel. This tradeoff concerns
the frozen schedules, bank model and declared receiver.

The [SDXL K-packet comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/de31abcf658638346b6c459e6f29418656b5f1cb/reports/statistics/2026-12-20-sdxl-format-granularity/README.md)
changes the physical format while fixing the logical reduction order.
For channel-outer lowering, nine ready K128 parts form four full
K256 packets and leave a half-packet. For spatial-outer lowering,
one ready K128 part cannot issue as a full K256 packet. Paying
a padded tile or a BF16 seam restores an early action but does not
beat the tested uniform control at the protected first and final
deadlines. The conditional mixed-format frontier at 128 B/tick
comes from post-fence dispatch and disappears with inline packing.
The numerical fixture checks equality on an exactly shared BF16 and
E4M3 alphabet under the stipulated FP32 order. A regrouping
counterexample changes the result even with exactly shared operands.

The [simultaneous-port deadline check](https://github.com/Vokerlee/tensor-inference-experiments/blob/293f723316d4f543f6bf16c7106b6f53362316cb/reports/statistics/2026-12-20-deadline-port-cores/README.md)
extends the graph deadline test with partial compulsory work,
contiguous occupancy and concurrent port needs. It preserves all
17 witnessed pairs. The simpler chain and contained-work tests
already exclude all 242 rejected pairs out of 840 on SDXL and SANA.
The extra checks distinguish two constructed lock conflicts, but
add no exclusions to these two archive families. The full refined
screen takes 2.19–6.20 times the host CPU cost of the compared
dispatch policies. Reserve these refinements for cases with
tight fixed windows that can preclude a continuous common slot.

The [address and port preflight](https://github.com/Vokerlee/tensor-inference-experiments/blob/2f054961b718908d8cf8acf408c23d0484d30091/reports/statistics/2026-12-20-lease-port-preflight/README.md)
checks a four-pass LTX capacity threshold and a separate
SDXL shortcut reader. Checking every contained release and
deadline window still leaves all 40 SDXL task graphs open.
Adding FIFO to the critical priority recovers four witnessed
calibration improvements. The held four-tail profile has
no improvement in its recorded menu and remains unresolved
by the bounds. Dropping the physical last-reader edges
produces premature writes in eight placements per profile.
Legal ownership, an impossibility bound and a verified
winning schedule are separate checks in these cases.

The [bounded SDXL row-cohort study](https://github.com/Vokerlee/tensor-inference-experiments/blob/d744af1040439913e911094ad4ad622e8603ca8c/reports/statistics/2026-12-20-sdxl-row-cohort/README.md)
compares early Conv2 work with a waiting schedule that can also
emit small spatial cohorts. In the 2 MiB tail at DMA 32 B/tick,
a 512-row FP32 prefix plus a common late suffix preserves the
producer statistics deadline and advances both outputs by
11,000 modeled ticks. The full prefix finishes sooner but
delays the statistics by 7,760 ticks. At 1 MiB and 128 B/tick,
the apparent final gain with a backed 512-row prefix also
misses that deadline. At 256 B/tick the backed prefix passes.
These results require distinct checks for the useful first
output, the producer fence, the final result and temporary
FP32 storage. They concern a finite tail and one K contract,
with no multiplication of the advantage across the spatial map.

The [SDXL receiver composition](https://github.com/Vokerlee/tensor-inference-experiments/blob/d85ee30b4e5802beb4d6fc7366d3d03d837c39e9/reports/statistics/2026-12-20-sdxl-cohort-composition/README.md)
extends that tail with a charged vector activation and a separate
BF16 projection case. The latter can wait and batch the full tile
to load each weight block once. The best deadline-preserving early
source schedules still advance both consumers by 7,420–17,152
modeled ticks in three of four profiles, with equal peak within
each selected pair. At 1 MiB and 128 B/tick, the admissible earlier
first output delays the final output. The strongest matrix
throughput control uses whole-tile batching in all four profiles.
These results support static scheduling of the early exact
prefix on a wider composed graph. They concern controlled
successors of the SDXL tile, with no native latency measurement.

The [normalized-row replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9725288970153514b1bb09911c8f72250a07f758/reports/statistics/2026-12-20-glu-normalized-receiver/README.md)
places the gated residual and a declared row LayerNorm after the
halo calendar. On the frozen recompute route, early panel processing
advances the first residual by 11,528 modeled ticks, while delaying
the first complete normalized row by 14,040 relative to priority for
the first complete row. Direct carry still misses the best first-row
deadline by 1,536 ticks on one ARG bank; it meets it on two banks
and saves 32,740 final ticks under the same first-row policy.
The independent SDXL GroupNorm trace has a spatial group fence.
For 256 channels the first globally available N128 producer panel
enables either nine ordered K128 tiles or one, depending on lowering
order. First-result availability follows the required support of
the next operation. The SANA values check the native residual
operands and equality under the declared reduction order, with
no native LayerNorm timing or kernel-equivalence claim.

### Transfer to a skip-add residual

The [SANA residual replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/cd64dc91c12fa5696480ab03b1dcef7629e86daa/reports/statistics/2026-12-20-sana-residual-bank-last-read/README.md) traces a skip through
pre-GLUMBConv normalization and a rounded gate and add after projection.
The skip address is reusable after the add reads it. With two single-port
banks and downstream output reads, the best tested static alias and
separate layouts both finish in 32 modeled ticks. The charged storage
subtotal falls from 10,240 to 5,632 B with aliasing. Both layouts fail
the faster arrival stream with a two-word projection queue on one bank.
Relative to Winograd, this transfers the liveness rule to a residual
reader at equal BF16 outputs. The capacity saving is contingent on
skip storage and bank mapping, and the calendar starts after skip
preparation. It does not give a new runtime selector.

The [logical-capacity and address replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ee7938fdb1d3ac8fb6af658975a2e5717482248d/reports/statistics/2026-12-20-sana-relative-capacity/README.md)
gives the same 19-word compulsory bound for both layouts. The
first read holds all 18 skips and a projection. At the first
downstream read of a row the relative graph guarantees nine
completed outputs. The two-bank schedules can achieve their
best completion at 19 logical words, while one bank at fast
intake needs 27 and a deeper projection queue. At the same
two-bank stripe, a static output address can reuse the preceding
skip slot on its bank. The checked calendar is still 32 ticks
and the modeled subtotal is 6,144 B, between same-panel alias
at 5,632 B and full separate ranges at 10,240 B. Thus the
logical bound screens capacity, and the static address choice
can realize a much smaller reservation without changing bank
service or numerical precision.

The [finite skip continuation replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/b05291f95a5a4ef563293fd941cc1c11adf1a931/reports/statistics/2026-12-20-sana-skip-continuation-budget/README.md)
keeps the first normalization and matrix path exact. At the
remaining rounded add, every sampled row retains BF16 under
the unrestricted finite continuation and the tested budgets.
A future-aware oracle compresses all 128 rows. A public
addend cap of 16 covers 65 of the recorded rows, allowing 34
of those to compress at the 1/128 source-norm budget if the
cap is guaranteed in advance. No capped result reduces the
ideal write-plus-read bytes on a single path. Reversible
storage instead saves 128–224 B per row after the extra
decoder panel slot, at additional transfer cost. These are
capacity and numerical conditions at one residual cut, before
any whole-graph quality or completion guarantee.

The [early SANA projection-omission replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/e6a36e3fd2d5762334d236df6f31d0c4e165178c/reports/statistics/2026-12-20-sana-early-projection-omission/README.md)
checks whether the available timestep gate allows an entire
N128 result panel to be elided before projection. None of the
896 sampled rows permits zero fill of a full panel, even with
the actual future projection. The smallest measured omission
error is 1.352% of the skip norm, above the 1/128 budget.
A fixed mean projection substitute trained on the earlier
call also leaves every held panel needed under the declared
budget. The result excludes this whole-panel action even
with ideal information. The distinct attention witness
required an exactly absent contribution; early modulation
alone does not supply that condition in this SANA cut.

The [exact lease across the SANA residual join](https://github.com/Vokerlee/tensor-inference-experiments/blob/a3ed671d85d39dfd94fcacb4dd2719bf0bd72591/reports/statistics/2026-12-20-sana-skip-compact-lease/README.md)
compares a synthetic two-bank lease through the first residual-row
write. Encoding only the skip opens the lease at join start on all
448 cohorts. Restoring raw output consumes that space, and no tested
cohort has a legal byte schedule at the 32-tick deadline, even when
its ordered events are retimed with ideal fused decode. Encoding both
edges preserves the bitwise reference. Uniform 224 B slots fit all
captured panels, support the declared lease at actual addresses and
remove the fragmentation of variable first fit. The placement depends
on the record-size contract, prior compaction service and ideal codec
service within the already scheduled read and write ticks. The capture
therefore supports an address design conditional on those resources.

The [SANA partial-result replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/b4ed64ec4743ae9ac972ed0e25386b1e3a1b3f3b/reports/statistics/2026-12-20-sana-skip-prefix-window/README.md)
uses an existing prefix at K2,048. After the last LHS load
the unchanged schedule leaves at least 1,280 ticks until the first
skip read. The prefix plus the remaining input norm certifies no
narrow skip on either tested block. An offline exact absolute
suffix bound can admit some, and the actual late receiver admits
all 64 sampled rows. Both FP32 and FP16 feedback give the same
counts. Even an admitted change keeps the original raw backing
allocation until the prefix decision and adds a rewrite to the
backing traffic. The comparison separates observation time,
numerical coverage and the value of the released storage.

The [joint SANA format replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/695284cdaf1c40ef23e43fa87f19c601f26884e6/reports/statistics/2026-12-20-sana-joint-skip-feedback/README.md)
permits feedback and skip errors to meet a shared BF16 residual
and normalization contract. In the exact search menu the shared
criterion allows 62 compact skips instead of 52 under a flexible
split at the existing feedback width. Full INT8 feedback is legal
on 54 rows under both criteria. The held block still selects the
previous static eight-panel layout and raw skip. Keeping the same
feedback choices, a late skip rewrite adds 51,885 model ticks and
does not remove the original peak backing allocation. The numerical
gain is therefore a narrower settled value. A deployable gain
requires a way to prepare that representation upstream.

The [graph route screen](https://github.com/Vokerlee/tensor-inference-experiments/blob/cdee819cf1966009115482e46267ff140d650688/reports/statistics/2026-12-20-graph-route-screen/README.md)
uses a legal static schedule and lower bounds on unavoidable
service and live bytes. In the Wan comparison it finds all five
exact improvements from an independent source-read port, rejects
six alternatives and abstains once. Five of the rejections use
a result-service refinement evaluated retrospectively on the
same grid. At 14 KiB, the continuous Winograd case proves a
capacity benefit as well as an attainable 3,394-tick calendar.
The separate GRN, LTX and SANA controls distinguish insufficient
service, information that arrives after its dependent decision,
and an initial backing peak that late rewriting cannot undo.
These controls do not certify every numerical format or compare
direct convolution with Winograd under one error contract.

The [two-deadline SANA transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/805858987556af6f02f91379bec591dec5b26199/reports/statistics/2026-12-20-sana-qkv-route-screen/README.md)
freezes the resource screen before verifying its decisions. A
reserved first K128 issue gives a legal witness at both the
first QKV and raw-skip deadlines. The strongest verified
prefix schedule finishes 80,282 model ticks sooner than the
fixed menu. Compulsory work still leaves the ranking unresolved:
even after charging complete phase barriers, the fixed lower
bound lies 78,461 ticks below the forecast prefix witness.
Lifting only the raw-skip deadline leaves both exact winners
unchanged. This limits the current selection rule to cases
where the bounds separate, while preserving a constructive
prefix schedule for this graph.

The [resource-order transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/7cba7ce1ed0de151a2425035b6f0526f1f6921d5/reports/statistics/2026-12-20-route-order-transfer/README.md)
constructs a prefix schedule by retaining the original port
orders. It recovers 45,466 of the 80,282 SANA model ticks while
matching the best first QKV and raw-skip outputs. Substituting
only the independently scheduled DMA order reproduces the
remaining improvement in the matched trace. On SDXL, adding a
Conv2 predecessor for the shortcut reload makes all 684 early
port orders cyclic. Removing that predecessor preserves the
old orders and leaves a useful fallback. In four layouts the
inherited witness is 232 or 256 ticks faster than the newly
scheduled alternatives. This motivates retaining a feasible
witness across readiness changes and reopening only the
resource order implicated by the dependency or timing gap.

The [selective order repair](https://github.com/Vokerlee/tensor-inference-experiments/blob/13f33151378e7ccfc2e083210a78a348076cab50/reports/statistics/2026-12-20-route-order-repair/README.md)
chooses the resource order to reopen from the graph. In SANA
it selects DMA and recovers 24,716 of the residual 34,816 ticks
without using the target order. It also recovers a legal
schedule on all 228 SDXL layouts with the added dependency.
The separate validated INT8 format reduces final time by
only 170 ticks with matched lifetime placement, against 84,941
when the released capacity stores another 220 normalized rows.
The inherited order misses the early raw deadline by 118 ticks,
and the selective repair does not close it. The comparison
identifies placement of the released storage as the source of
most of the measured benefit and exposes a limit of the single
repair pass.

The [retention address forecast](https://github.com/Vokerlee/tensor-inference-experiments/blob/e17fe35d9a2d09d58aef584528f54e86f4013ebc/reports/statistics/2026-12-20-retention-address-forecast/README.md)
counts saved transfers from the lifetime of a physical result
slot. Around the first SANA QKV boundary, an extra slot serves
two rows below the boundary and one above it. The forecast
matches the traffic of all nine new calendars. None meets
both inherited deadlines. On two archived SDXL shapes, a shared
DMA write and restore exactly replace the displaced spill and
reload traffic in 144 matched layouts. Completion can move in
either direction at that fixed DMA volume. These controls
support screening placements by lifetime and per-port service,
with a deadline witness required before cutting capacity.

The [LTX precursor-bound replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/affcf73ab0365e57e62481977acddb1a177633a4/reports/statistics/2026-12-20-ltx-skip-precursor-bound/README.md)
uses captured attention and feed-forward inputs with an
archived fixed-W8 reference projection. Outward input norms
and static weight bounds certify a saving of 64 B after
metadata on two of 32 rows at the 1/128 source-norm budget.
A peak measured after projection saves capacity on every row,
with a median of 1,824 B. Refining the early statistic to
K groups adds no benefit. None of the early, late or
future-aware choices reduces transfer bytes on the single
write-plus-read path. The result separates the availability
of a computable early bound from its ability to support an
early placement gain.

The [signed LTX prefix replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/b4f54300d536d3108a6d06f26f66b27a56a3b7da/reports/statistics/2026-12-20-ltx-skip-prefix-interval/README.md)
uses the partial accumulator and a scalar bound on the unread
suffix. Under the original full-row budget, with 30 untested
panels kept exact, the half-K signed interval admits one INT8
panel in each of 16 rows at the tighter tolerance. Its symmetric
cap admits none. The selected mask is the same in both capture
families and matches the strongest fixed and exact-error
controls. Late conversion reduces the selected payload by 96 B
after the decision but increases single-read traffic by 320 B.
The tighter certificate gives no demonstrated advantage over
the fixed mask on this cut.

The [join test](results.md#normalization-and-a-projected-skip)
uses the dependency below. A shape trace identifies the shared input
and the join. It cannot certify the shift response, the attainable
offsets or the rounding margin.

The [SDXL projected-shortcut comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/f4db534a116831a381e0125d49cddf7c96b6b2d3/reports/statistics/2026-12-20-sdxl-shortcut-frontier/README.md)
uses a different fan-out. The source feeds GroupNorm and a 1×1 convolution
whose half-width BF16 result feeds the add. When the original is already
backed, spilling the projected result costs the same bytes as rereading
the raw input. Holding the projected result can avoid both transfers and
changes the retention choice on narrow DMA. The comparison exhausts
static partitions by row count and exposes cases where adding a read
port lowers the per-cohort service floor beyond that partitioning.
Neither full projected map fits the 64 MiB memory, and the intervening
spatial normalization prevents recycling the same retained budget for
every cohort. The trace establishes the dependencies and dimensions.
The floor comparison leaves full-layer scheduling and an achievable
completion time open.

The [shared SDXL calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/03f1dbdef060abdfcb36094d7c2b8e01cda33a48/reports/statistics/2026-12-20-sdxl-shortcut-layer-calendar/README.md)
schedules both main convolutions and the shortcut on the same matrix
array. The added reader removes 8,192 ticks of argument-port work from
the winning narrow-DMA plans, while both persistent storage budgets
give the same completion as the shared-port control. The best
tested static placement saves up to 2.37% on the modeled tile against
late-only projection. This closes the isolated shortcut's port
argument on this task graph. It gives a compiler choice contingent on
backing bandwidth and persistent capacity, with whole-layer impact
bounded by the normalization barrier and the active working set.

The [shared-source GroupNorm replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/3a9e0814ea9ea5e9721e51f2af86f6d395956d88/reports/statistics/2026-12-20-sdxl-groupnorm-shared-source/README.md)
checks raw ownership on the same tile. GroupNorm1 can use the
source that the shortcut still needs. GroupNorm2 receives the
Conv1 output at a different address. With the original spatial
statistics already available, reconstructing normalized LHS
batches repeatedly raises the vector service charge. Separate
vector and argument service hides that work on these calendars.
The fused route reaches 537,697 ticks against 553,360 for the
best archived static at 128 B/tick DMA and 512 KiB persistent
shortcut capacity. The staged variant also improves that case.
Locking both ports through reconstruction reverses the choice
at 128 KiB and leaves a smaller gain at 512 KiB. This makes the
source identity and service overlap explicit admission conditions.
The shape trace has no native values or statistics publication times.
The result is a modeled interior-tile comparison under the declared
arithmetic and aggregate input access, with whole-layer impact open.

The [banked reconstruction comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/696e47ba69139a8db5cb18da159b6bc69016b052/reports/statistics/2026-12-20-sdxl-banked-reconstruction/README.md)
charges identical addressed gathers to the raw and normalized
operands. At narrow DMA the fused route beats the recompiled
static plan, while staged and coupled-port variants lose.
At 128 B/tick DMA and 512 KiB, the fused route advances Conv1
and the final tile, but reaches the spatial fence 14,165 ticks
later. Checking both endpoints without the fence would select
a route that breaks the required schedule. The conservative
serial composition of 256 interior tiles at 32 MiB persistent
shortcut capacity preserves the last Conv1 and first output
deadlines and reduces modeled final time by 0.71%. It charges
the aligned halo reads anew per tile. The comparison inherits
preavailable GroupNorm1 statistics, aggregate DMA and RHS
service, one working tile and the assumed finite arithmetic.

The [normalization word comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/0fe0922adbcf4273b2e3edb3b5b77112cd8a15d1/reports/statistics/2026-12-20-normalization-state-words/README.md)
checks the arithmetic assumption independently of the placement.
In the controlled SDXL-shaped GroupNorm test, saved FP32 statistics
reproduce every gathered BF16 operand when the source group and
rounding points are unchanged. Some changes to evaluation order
alter operands while leaving a later rounded contraction unchanged
on the tested receiver. For native LTX, a saved FP32 inverse RMS
and the original BF16 boundaries reproduce all 327,680 captured
SiLU words. Removing the rounding after RMSNorm changes 58,799
words. Fusing the affine multiply and add changes 86,803. This
supports a finite-arithmetic admission contract tied to the
producer, statistics and actual consumer. The numeric SDXL test
uses fixtures and the native result belongs to LTX, so native
SDXL word equivalence remains unverified.

The [barrier allocation comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/178eaa31b6d306e1da0775d03a3674ce7e5c52fe/reports/statistics/2026-12-20-sdxl-barrier-allocation/README.md)
allocates one persistent budget across the audited tile phases.
At 32 MiB, the best fixed heterogeneous plan for the K256/N128
cut retains 256 projected rows in half the cohorts. It saves
3.13% modeled ticks over the best late-only candidate. The
additional shortcut reader gives no advantage at the same
capacity on either cut. Against the optimal tested placement
with no persistent reservation, a serialized extra bridge at
32 B/tick would erase the storage benefit. The complete model
replicates interior tiles and uses one working slot per phase. It
provides a storage allocation and a service threshold to check
against a physical device.

The [shared DMA replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2f04807617ca5721495e244d7b298cd7826d58d9/reports/statistics/2026-12-20-sdxl-shared-bridge-window/README.md)
charges the retained shortcut's two global trips. Under the
original transfer granularity, the pooled allocation still
reduces modeled time. When the same port can dispatch 32 KiB
bursts for all backing transfers, both cuts select zero
persistent reservation from the tested layouts. Changing only
the projected reload window still changes individual tile
times. In the K512/N256 pair retaining all projected rows,
starting its read at the spatial fence saves 15,664 ticks
over waiting for Conv2, even though it delays a main weight
fetch. The two-phase service floor cannot decide these
comparisons. This makes the competing DMA schedule part of the
test for a practical retention benefit.

The [GroupNorm dependency audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/cd68858a9cbdc09f6ae7bb3833395784d73c95e1/reports/statistics/2026-12-20-sdxl-groupnorm-k-dependency/README.md)
uses the 32-group shape trace and two declared K orders. On the
256-channel input to Conv2, the first complete producer N128
panel enables either nine consecutive K128 panels or one.
The 128-channel cut has a single producer panel. At a 32 MiB
shortcut reservation, a full-map early N128 output panel would
need 128 MiB of FP32 continuation and at least 191 MiB of additional
backing traffic in the same inventory model. This rules out
a resident map-wide continuation under that capacity. The
shared-DMA floor leaves the timing comparison open. A finite
control checks exact interruption in the same arithmetic order
and gives a counterexample to assuming that a change of K order
preserves the finite result.

The [group-ready SDXL halo replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/983a13ef30ee746e79ee00ae566d79e265cb604d/reports/statistics/2026-12-20-sdxl-groupnorm-stream/README.md)
checks whether the SANA stream applies when normalization statistics
have a spatial scope. The shortcut reads the original block input.
Conv2 receives the Conv1 output through GroupNorm and SiLU, so the
shortcut's raw representation cannot replace its own source. At
32 B/tick, with addressed halo reads, fusing transpose and GroupNorm
preparation advances the first output by 11,400 ticks and the final
output by 57 ticks versus matched chunked storage. Both move the
same backing data. The first output gains even though the first
late panel's preparation finishes later. The gain concerns the
downstream schedule at equal quality. It is distinct from SANA's
saved backing write.

A [matched order control](https://github.com/Vokerlee/tensor-inference-experiments/blob/5dfb5ff3a5abc9dd5de1cc9043d6aec712c6fa13/reports/statistics/2026-12-20-sdxl-resource-order/README.md)
crosses fusion and chunked storage with both shortcut orders. Moving
the shortcut first in the chunked route advances the first output by
10,632 ticks. With that order, fusion adds 768 ticks of improvement.
With Conv2 first, fusion delays first output by 10,818 ticks. Making the
intermediate transfers free in the original order leaves first output
unchanged. The actual fused dependencies also form a cycle with the old
resource orders. A route-selection model therefore needs to evaluate the
placement together with the feasible order across the residual join.


The [paid SDXL prefix calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/c14d331899c784d139cd1022eb15aff0b8b41dbf/reports/statistics/2026-12-20-sdxl-groupnorm-prefix-calendar/README.md)
schedules two remaining producer tiles and a selected consumer
tile on the same matrix. Within the channel-outer order, nine
early K128 blocks and a 512 KiB FP32 continuation shorten the
modeled cut by 3.50–5.27% relative to the strongest tested early
preparation controls, with equal resource service totals.
Restricting the same order to one block substantially reduces
that gain. The spatial-outer order's one-block path ties at
128 and 256 B/tick and saves 1,024 ticks at 32 B/tick. This
supports a static ordering and placement choice for the tail
with declared partial GroupNorm readiness. It leaves the
frequency of such overlap on the full map and a native
comparison of the K orders open.

The [two-output prefix window](https://github.com/Vokerlee/tensor-inference-experiments/blob/24130ad61e3605ef84071aeb76c4c49b283d23cc/reports/statistics/2026-12-20-sdxl-groupnorm-prefix-window/README.md)
fits two exact FP32 continuations in 1,966,080 B using ordered
compaction of each final BF16 output into retired addresses.
With two producer tiles and 32 B/tick, the second prefix
removes 32,768 ticks after the spatial dependency clears and
adds 33,696 ticks before it. At 128 and 256 B/tick the pair
wins the same comparison. On the full map, a 32 MiB shortcut
reservation leaves at most 68 of 256 consumer tiles with
one resident N128 checkpoint, even if the entire local result
arena is offered to that state. This is a capacity ceiling.
In the archived GRN control, the reciprocal depends on
all channel norms, and the same exact independent-prefix
rule cannot expose FC2 inputs.

The [SDXL queue-observation comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/e5db8bce4657f458a9728a96498ba81137a04440/reports/statistics/2026-12-20-sdxl-prefix-queue-observation/README.md)
injects a shared 512 KiB DMA request at three graph phases. One
fixed placement and priority per geometry match the best placement
for every tested release, even though elapsed time changes.
At 32 B/tick a single checkpoint remains best. At 128 B/tick the
two-checkpoint compact plan remains best. An audited shared-prefix
fork charges 16 observer ticks and exposes the pending near-fence
request before dispatch. The same continuation wins with either
observation, within the fork's restricted alternatives. This
contrasts with Wan, where the observed packed lengths can change
which extents and command deadlines fit. A predictor of elapsed
time alone does not establish a reason to provision a selector.

The [SDXL result-slot comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/32dcf13c42ebca921d5cd06e26f5889bb3847712/reports/statistics/2026-12-20-sdxl-result-slot-credit/README.md)
instead gates a conflicting address interval on a neighboring
shortcut stripe's last read. A controlled release change at
128 B/tick moves the optimum from two resident checkpoints
to a spill or a single checkpoint. A bounded causal wait
improves the two-producer early and near fixtures by 6,000
and 2,160 modeled ticks against a common static strategy,
but a late timeout incurs 12,048 extra ticks. It loses
on the equally weighted fixture mix. The read-completion
event secures the address handoff. Its absence reveals no
upper bound on the wait, so a safe allocator can still be
a poor dispatch policy. The cost of the committed prefix
also restricts the available fallback.

The [protected release comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/39333b29a41e1dcbf2043fca25d3348abba689f7/reports/statistics/2026-12-20-result-release-contract/README.md)
checks a constructive time promise from admitted descriptors
and reserved port order. An SDXL shortcut's ready last read
has a 2,048-tick bound. The earlier normalization root leaves
a much longer command closure and misses the same reserve
window even under protection. ConvNeXt's encoded lengths
tighten the retirement bound but two sampled packets still
exceed a 16-tick ingress interval in both captured blocks.
The reservation can advance a slot's release while leaving
whole-graph completion unchanged or increasing it. The
availability of a deadline contract therefore depends on
the actual ownership boundary, and meeting that deadline
has a separate cost to the rest of the graph.

The [range handoff comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/d3dba24359b834980a0790fa2776ca7af793c60b/reports/statistics/2026-12-20-range-ownership-handoff/README.md)
changes what can be released. In SDXL at 128 B/tick, reading
only the conflicting 128 KiB of a neighboring stripe permits
two resident panels while the disjoint half stays live. With
that half ready first, keeping the panels saves 9,200 modeled
ticks versus the best whole-slot placement on either tested
tail, with the same paid vector staging. The causal selector
wins when the conflict retires early and loses on late
retirement. In ConvNeXt, both captures benefit from earlier
raw ownership transfer with one ingress slot and a paid
encoder copy. Splitting the transfer into halves saves another
138 ticks versus returning the whole slot after both copies.
With two ingress slots the previous schedule remains better.
The handoff is useful when the released range enables a
different action before its critical service window closes.

The [LTX format handoff](https://github.com/Vokerlee/tensor-inference-experiments/blob/3be5fd4114121f16e0d6298784eb4f2523c0a4a8/reports/statistics/2026-12-20-ltx-inplace-format-handoff/README.md)
links that address choice to quantized arithmetic. An
in-place BF16-to-E4M3 conversion reproduces the validated
fixed mask's codes on 320 native receiver inputs. At 24
and 32 ticks between arrivals, an ingress statistic lets
both in-place and disjoint destinations fit in 1,536 B.
A local rescan adds service and can defeat the aligned
address plan even when the live-byte bound fits. In each
cohort, two distinct BF16 arrangements have the same
E4M3 code sequence and exact input sum of squares. An
exact late reader can still distinguish them. Release
of the raw range requires a contract covering each
remaining consumer of its numerical information.

The [reversible LTX layer comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/0e11d42fc01360f32acb977ae2d3195b27d2a0d5/reports/statistics/2026-12-20-ltx-reversible-format-layers/README.md)
keeps the early E4M3 codes and holds enough information to
restore the original BF16 bits. It verifies both readers on
1,920 narrow panels. At 4 B/tick, for one potential exact
panel under tight local capacity, backing only the residue
reduces modeled completion by 64.35 ticks relative to the
mixed exact control. The separate aligned layer occupies
the same number of bytes as BF16, so the win comes from
which bytes use the slow port. With six exact panels a
mixed local/backed exact plan is faster end to end under the
tested assumptions. Its choice diverges from a plan selected
for first-consumer readiness. At 32 B/tick the residue route
does not improve the tested mixed controls.

The [producer-lease comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/1bd6e348a15911eae82b9cbb57f6d16899f86a1f/reports/statistics/2026-12-20-ltx-producer-lease/README.md)
bounds how long an admitted producer may hold its staging
address. In the one-exact-panel LTX cut, a declared 16-tick
lease lets the other narrow panels bypass local capture and
leaves room for an exact BF16 panel. This gives a 47-tick
modeled gain over the common fixed representation with the
same lease options. Without a lease, the charged selector
loses to that same fixed representation. A matched
independent ConvNeXt control locates the longest capture
behind a nonpreemptive weight transaction. Splitting the
weight stage shortens the worst verified capture from 135
to 33 ticks with one ingress slot and preserves a finish
advantage over the equally chunked append-only schedule.
The outcome depends on the issue granularity and retirement
contract, as well as which numerical readers are still live.

The [LTX disclosed-reader frontier](https://github.com/Vokerlee/tensor-inference-experiments/blob/c2e8ece3449f28b353e81cf9d3a6412706e48348/reports/statistics/2026-12-20-ltx-disclosed-reader-frontier/README.md)
places the one-versus-six exact reader disclosure after three
published panels. Both histories keep the same issued prefix
and the original early E4M3 codes. On the branch with one
exact reader, dropping two suffix remainders lowers the local
capacity needed for a four-endpoint deadline target from
1,696 to 1,536 B. The fixed search at that target includes
three issue priorities, a discovery-equivalent fence without
changing placement, and optional lease refusal. The fastest
all-reader FIFO plan remains static. This extends the compiler
comparison to a capacity benefit at matched receiver deadlines.
The disclosure is a controlled fixture and its timely
availability in native execution remains an open condition.

The [SANA first-K128 replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/3844609c5fe9b6ab7721f519882f9795c54e3e22/reports/statistics/2026-12-20-sana-qkv-prefix-issue/README.md)
builds an issue window from the actual LayerNorm-to-QKV
graph and declared port work. The group remains resident
for operand reuse while each matrix program consumes only
its required weight block. At the same arithmetic and
traffic, the best exact phased export shortens from
2,821,080 to 2,780,107 modeled ticks. Holding the full
group barrier after fragmenting DMA loses that gain.
The fenced route certifies 2,177 ticks at the first
program boundary and observes 1,152 with concurrent
result reads. Subdividing 32 KiB transfers into 4 KiB
commands adds service without exposing a smaller
numerical consumer unit. Here the compiler can select
the ready prefix from declared dependencies.

The [QKV argument lease replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/6dcd9063fa44c47cf784af9ce2630719113e3963/reports/statistics/2026-12-20-sana-qkv-lease-reuse/README.md)
retains the last exact BF16 argument at its existing address
and reverses the next group's traversal. One 128-row tile
leaves room for six RHS panels, avoiding four of the original
40 reads. Adding a second tile reduces RHS residence to five
panels. It gains ten hits but still needs 38 reads against
36 with one tile. The unchanged-capacity single-tile schedule
saves 17,660 narrow-profile ticks and 4,100 wide-profile ticks
relative to the fastest reload control, meeting its row-zero
deadline in both cases. The strongest two-tile candidates miss
that deadline. This transfers the ConvNeXt capture-lifetime idea
to repeated matrix readers while the distinct BF16 residual
remains live for its later skip.

The [SDXL neighbor migration](https://github.com/Vokerlee/tensor-inference-experiments/blob/875cfed67b00286d214b8a026aa426ff4b994a69/reports/statistics/2026-12-20-sdxl-neighbor-range-migration/README.md)
transfers the idea of releasing only an intersecting range to a
different owner and consumer. When the conflicting reader is late,
a staged copy of 128 KiB of the neighboring shortcut opens the
resident Conv2 checkpoint. It charges 256 KiB of backing motion
against 1 MiB for spilling and restoring the whole checkpoint.
The frozen entry rule saves 9,296 modeled ticks at 128 B/tick
for both producer counts. Serving the ready neighbor first recovers
960 of the 1,376 ticks lost on that output, at a cost of 32 ticks
to the whole cut. At 32 B/tick with four producers the same
priority costs 35,348 ticks. This keeps both output deadlines and
the shared transfer path in the criterion for placement.

The [split SDXL checkpoint comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/69d865568bf12be2d87a0e22398380ceab00bed7/reports/statistics/2026-12-20-sdxl-checkpoint-range-spill/README.md)
leaves the BF16 neighbor in place and diverts two 64 KiB FP32
batches at the producer. This reduces the checkpoint's backing
round trip from 1 MiB to 256 KiB and fits alongside the full
neighbor in the 2 MiB result arena. At the archived ready-half
deadline of 60,497 ticks, the split finishes 4,528 model ticks
before paid neighbor migration with matched port reservation.
At the tighter 52,513-tick deadline, reserving each port until
the ready half's last use lets both routes deliver that half at
tick 6,160. Neighbor migration then leads by 864 ticks at equal
targeted backing volume. This distinguishes physical feasibility
from a deadline-dependent ranking of two exact placements.


The [late checkpoint destination replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ceba2deb5ae7c523344b9133017eced6f0bac09d/reports/statistics/2026-12-20-sdxl-late-tail-binding/README.md)
checks the last-reader credit only before the two conflicting
returns. Earlier convolution work and the physical overlap
range are identical across the branches. Moving independent
producer preparation into the common prefix removes up to
30,464 modeled ticks compared with fencing every later
command. At the 6,160-tick neighboring deadline and 128 B/tick,
the hoisted resident branch improves the best established
schedule by 240 or 159 ticks in the two early fixtures.
Near or late credits incur 2,129 or 2,353 additional ticks
under the same deadline. The legal late-binding mechanism
reduces the cost of waiting for information, while the
forced common checkpoint still loses to stronger static
placement in those fixtures.

The [dedicated SDXL reader credit](https://github.com/Vokerlee/tensor-inference-experiments/blob/72e6438d4763a1f81d63f351bf15aa8b1acea5e7/reports/statistics/2026-12-20-sdxl-reader-credit-delivery/README.md)
uses the mandatory last-read completion as one registered bit
at the exact checkpoint destination fork. The one-tick control
and ideal delivery give the same total times in the matched
two-tail comparison. Early credit avoids 256 KiB of backing
and gains 1,248–1,280 ticks against the common static plan.
Withholding the same signal through the fork eliminates those gains.
If the read has yet to complete, even ideal delivery leaves costs
of 560–752 ticks relative to static. Fixed destinations with the
same prefix enter the static comparison. The common static plan
retains lower worst-case regret. This extends the observation
test from a numerical P/V certificate to exact address placement
and isolates an earlier schedule commitment from the cost of
transmitting the observation.

The [SDXL slice reuse replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ef6d74e803f263974431c50ab811b350754ef5f5/reports/statistics/2026-12-20-sdxl-checkpoint-slice-reuse/README.md)
transfers the physical last-read check to two 64 KiB Conv2 returns.
At DMA 128 B/tick, the first neighboring slice can retire
3,080 ticks before the second in the tested late schedules.
A separate exact dependency moves one return ahead of
the remaining reader and saves 256 ticks over the coarse
gate. Spilling only one slice halves that checkpoint's
backing traffic, while the established exact migration
still finishes earlier under the same ready-half deadline.
The result distinguishes an earlier valid address from a
change in the best complete schedule.

The [QKV boundary exchange](https://github.com/Vokerlee/tensor-inference-experiments/blob/d8f8f1df58300a8546d066c967fc91b0e52d8d02/reports/statistics/2026-12-20-sana-qkv-boundary-exchange/README.md)
uses the remaining 32 KiB as a rolling exchange between activation
and weight records. A paired edge schedule interleaves two exact K
reductions. Each weight or activation range is reassigned only after
its last read, keeping the six-panel width. At narrow service the
address-remapped schedule saves 7,159 model ticks against the
single-tile control, and the explicit copies save 3,063. Both meet
its row-zero deadline. At wide service both lose 5,889 ticks and
miss that deadline. The exchange avoids a 294,912 B activation
reload at the cost of 4 MiB of FP32 feedback traffic. It provides
a finite witness for time-varying residency and also a counterexample
to choosing it on capacity alone.





The [whole-layer dataflow check](https://github.com/Vokerlee/tensor-inference-experiments/blob/ff54084139ade10fcb1caf200f6a4209354ed972/reports/statistics/2026-12-20-residual-layer-placement/README.md)
extends that comparison to the full 1,024-row SANA geometry and charges
RHS reloads and row assembly. At 2 MiB of result memory both resident
skip layouts use 28,737,536 backing bytes. On-demand skip with a
K-streamed layout uses 25,722,880 while keeping a larger FP32 working
set. Whether that improvement pays depends on partial feedback and
the ability to service resident weights. In the ConvNeXt geometry
both weight panels fit in argument memory, and every layout reaches
the one-pass backing inventory. The same lifetime saving can therefore
have different consequences at whole-layer scope.

The [FP32 feedback price comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/5c1254a2b892b291246846c05f57cacab8569405/reports/statistics/2026-12-20-residual-k-span-feedback/README.md)
accounts for stored partials, reprogrammed weights and DMA reservations.
With 342 near-core vectors, SANA favors complete K at equal transfer
prices and shorter K windows when backing transfers are sufficiently
expensive. A 128-vector case with rolling LHS staging still separates
the tested families at the priced-transfer bounds. The ConvNeXt
geometry highlights a different regime. Backing traffic is unchanged,
but a small near-core context can make fewer RHS programs worth more
feedback under serialized service. A physical plan must account for
shared bank ports and overlap before attributing any finish-time gain.

The [shared-port calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/1aaa7eaad1a93b82aadd82572eba749043a6fa6c/reports/statistics/2026-12-20-residual-k-service-calendar/README.md)
checks three frozen SANA layouts at the same end boundary. With a 32 B/tick
shared DMA, K windows finish in 1,117,890 model ticks versus 1,791,224 for
the fastest scheduled alternative. Complete K provides the first full row
earlier. At 256 B/tick, complete K leads on both measures, and its feasible
finish is earlier than the windowed graph's critical-path bound. This
distinguishes a consumer that depends on one early row from a consumer
that awaits all rows. Both conclusions depend on the modeled ports and
a single near-core context.

The [feedback resource sensitivity replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/8d48877ce9dd0a9c2c19dd9e502561c75aaef6bc/reports/statistics/2026-12-20-sana-feedback-resource-sensitivity/README.md)
separates the capacity of retained partials from their
transfer service. At 1.5 MiB and 32 B/tick DMA, a nine-context
FP32 overflow per full cohort lets an eight-block plan move
from 341 to 342 rows, reducing the cohort count from four
to three. It saves 184,049 ticks over the same K order at
341 rows. Paid narrow storage has a faster realized full-layer
schedule, but it gives up early row delivery. The exact-overflow
lower bound still overlaps the narrow schedule. This identifies
a precise static capacity boundary and an exact alternative,
with the numerical viability of narrow feedback left open.

The [shared cohort-to-QKV replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/85dfc7524a18fcb3a137f97e8fbfd31ca8691e46/reports/statistics/2026-12-20-sana-cohort-qkv-release/README.md)
carries the exact 341-to-342-row comparison through the next
SANA LayerNorm and QKV. The paired change saves 199,739 model
ticks to final Q/K export. An exact 256-row plan still finishes
earlier than the 342-row plan after giving the downstream
receiver its own storage within the same quota. With an early
tile, reusing the addresses of its 128 normalized rows saves
48,256 further ticks on the exact 256-row plan without delaying
its first tile. At 650,000- and 800,000-tick first-tile deadlines,
this exact plan wins the tested menu. The paid narrow plan has
the best later finish with more time for the first tile.
It remains a resource counterfactual until its accuracy is tested.

The [repeated-feedback precision replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/d49f2cc948ee06f26f478662276cd8a46bf3e797/reports/statistics/2026-12-20-grn-fc2-feedback-precision/README.md)
tests the numerical side of a one-beat representation on two
archived contractions. FP16 passes the 1/128 local receiver
budget across the tested ConvNeXt FC2 and long-K Wan schedules.
At the stricter ConvNeXt BF16-output budget, FP16 can still fail.
The tested causal guard admits no narrowed word under the
finite BF16 contract. In Wan, moving two INT8 writes later
raises temporal-contrast failures from zero to eight out
of twelve, even though their induced errors exhibit more
relative cancellation. Their larger individual perturbations
dominate. These results isolate format, placement and receiver
as distinct conditions for using one beat. The archive does
not verify SANA's half-width feedback.

The [exact FP32 feedback test](https://github.com/Vokerlee/tensor-inference-experiments/blob/911d03598ef4efce1a1dcd28c67f33a31e0c9952/reports/statistics/2026-12-20-fp32-feedback-transport/README.md)
keeps the original words and charges a 256 B transaction per separately
addressed record. Exponent frames, exact dyadic grids, and a frozen
constant-bit mask all require two beats on the 192 held ConvNeXt
and the 90 geometrically live held Wan records. The remaining six Wan
records encode in one beat on a dyadic grid, but all six are known
positive-zero prefixes under the static padding, tap-order and finite
arithmetic contract. The layout can initialize those sums without a data
transfer. For this interface and these exact receivers, compile the
known zero prefix and keep the raw live feedback. A jointly addressed
layout, different accumulator or different receiver would require
its own comparison and could change that decision.

The [full-panel ConvNeXt replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b1c8639679ad9f71b43ca48285192552ac7ea7e/reports/statistics/2026-12-20-convnext-full-panel-feedback/README.md)
prices three archived K256 groups with exact and narrow feedback.
At DMA 32 B/tick, the first-context deadline of 9,216 ticks
and final completion at 372,224 ticks need 132,096 B for
separate FP32 feedback and result storage, or 100,352 B for
paid FP16. Exact FP32 needs 66,560 B when the final reload
retires its address before the result return. This retains both
deadlines. Without the early deadline, exact complete K finishes
at 372,096 ticks and needs no feedback. A case for narrow state
requires a dependency or interface that prevents this reuse.
The comparison covers one captured projection panel and a
modeled eight-bit operand path.

The [sparse exact-lane comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/a805a1652a6e7060d3105bd741161b312daecf2b/reports/statistics/2026-12-20-feedback-exact-lanes/README.md)
fits a 127 B feedback record on the 96-active-lane ConvNeXt
cut by excluding four FP32 values when choosing the INT8 scale.
All 96 held rows pass the inherited 1/128 BF16 receiver
threshold. Uniform INT8 passes 47. At 1/256 the same mixed
record passes 56 while a fixed full-beat BF16/FP16 choice
can cover the archive. Neither early guard can certify
the tested prefix even when given its input group maxima.
The full-width Wan graph has room only for a lower base
precision under the same half-slot cap. Its tested
INT4-plus-exact-lane records fail the combined local contract.
These comparisons identify an empirical ConvNeXt capacity
opportunity. They leave its safe admission and physical
half-slot service open.

The [paired half-beat feedback replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/78a6c9bfcab61aaa1794ad38baf6f80594566a53/reports/statistics/2026-12-20-grn-half-beat-feedback/README.md)
models two adjacent records sharing a 256 B transaction at the same
96-lane context boundary. Packing pairs cuts feedback service bytes in
half, but the aliased single-context reservation remains set by the
final FP32 output. Exact complete K is faster at 32 B/tick DMA even
with zero feedback transport. At 256 B/tick the zero-transport control
only ties it, and every charged split misses the protected first
context. On this graph the physical packing result does not provide a
benefit against the complete-K static route. The looser held numerical
sample only authorizes the scope of the hypothetical format.

The [mixed-feedback and lane-layout replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/0d1a3f141f1793f10f0119b9904fcdfb60498724/reports/statistics/2026-12-20-feedback-lane-metadata-frontier/README.md)
permits a separate static format pair per ConvNeXt block. At the
stricter 1/256 contract, the strongest static choices put both
saves into one beat per save for all 192 archived rows. An
inline tag on the full padded output restricts the future-aware
oracle to 25 rows at that same capacity. Storing only the
96 active lanes lets the tag fit on all rows, with no transfer
gain over the static route. The existing causal guard remains
wide. The upper bound on adaptive value therefore comes from
the paid transaction granularity and the availability of
block identity, even when the sampled format choices differ
across blocks.

The [bounded SANA FC2 replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/cf5aae4ff6049e6e5d818daeffd41ef3b19bf8c3/reports/statistics/2026-12-20-sana-fc2-feedback-precision/README.md)
adds evidence at the scheduled K8/K16 boundary. It verifies
two native projection tensors against their archived hashes.
On 64 sampled rows, FP16 feedback has maximum relative
error 0.0695% after residual addition and 0.0693% after
a centered-normalization diagnostic. Both are below
the 1/256 local budget. BF16 also passes that budget.
This specifies an empirically viable one-beat representation
for the tested slice. The next block and final image
quality remain open to measurement.

The [mixed-panel format comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/dbbcf65bd934f76a248c9fa58269b75eb6366c76/reports/statistics/2026-12-20-sana-feedback-format-menu/README.md)
exhausts the K8/K16 FP16 and INT8 panel assignments. A fixed
layout selected on the first 16 archived rows uses INT8 in eight
of nine panels at each save and meets both local error tests on
all 64 rows. At the modeled first-tile deadline, it completes Q/K
export in 2,758,267 ticks versus 2,843,208 for fixed FP16. With
combined scale and format metadata, a row oracle saves another
54 KiB of feedback reservation. Its paid schedule takes
2,764,063 ticks and its free-flag control takes 2,748,191.
A smaller SRAM budget can therefore change which comparison to
make. A time advantage at the tested budget requires a cheaper
causal flag or other savings elsewhere in the graph.

The [restricted-SRAM replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/083fff2487d1f5c24a544b61b3aee14af714e81e/reports/statistics/2026-12-20-sana-feedback-capacity-choice/README.md)
adds smaller static tiles, packed feedback backing and one
shared scale line per panel. At 640 KiB the oracle avoids
131,072 B of feedback backing traffic. The compact static
plan comes within 278 ticks of the oracle through Q/K export.
At 656 KiB the static plan no longer spills and finishes
earlier. Removing the first-tile deadline favors the static
schedule at every tested capacity. The extra room can change
backing traffic without creating a substantial export gain.

The [early SANA residual replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c0df63603f34aea0d0da9ae499c0cc4541dd2aef/reports/statistics/2026-12-20-sana-fc2-early-residual/README.md)
folds the skip into the saved projection at K8 or K16.
Unlike the two live Wan operands, the skip and projection
here occupy separate memory pools. Combining them consumes
the same skip traffic, preserves the result reservation and
adds vector service. The K16 FP16 variant misses the 1/256
residual limit on one of 64 rows. Fixed FP16 passes it and
finishes in 2,843,208 ticks versus 2,863,420 at the
900,000-tick first-tile deadline. Even the original layout
can reuse every skip row's backing address for its outgoing
raw residual. Earlier release adds temporary free capacity
only when another value can use it in the interval.

The [physical placement replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/dd588081c2a830a9908e68d7a4c9c23e566a876e/reports/statistics/2026-12-20-feedback-slot-addressing/README.md)
separates allocation from access granularity. For a fixed Wan
trace, packing two FP16 states per line and releasing half a line
after the last read make the paired layout feasible at 12 KiB.
The search finds contiguous input addresses, and replay at those
addresses takes 3,554 ticks with sector access and 3,558 with
whole-line access through the same shared port. In SANA, aligning
the allocation by subgroup avoids preservation reads and retains
the capacity gain with whole-line access. These comparisons assume
known lifetimes and exception placement. They bound the benefit of
sector access for these schedules.

The [bounded wide-reserve replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c206a065cd6bcbe34a85e0f8ef0c8f047b4fdbcb/reports/statistics/2026-12-20-bounded-wide-reserve/README.md)
fixes group reservations before the SANA width flags arrive.
With at most 40 wide records in each 128-context group, issuing
the padded shared-port schedule meets the first tile at tick
884,596 and finishes Q/K export at 2,977,000. The matched exact
plan finishes at 3,020,680 under the same deadline. A cluster of
41 in one group violates the reservation even when the total
would fit across groups. The same study uses forced exact BF16
escapes on ConvNeXt. One carry byte repairs a line-assembly
obstruction, and the total retained bytes still limit the burst
to two across the captures. The SANA comparison needs a
numerically valid flag supplied in time.

The [exception-budget replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ed5f4cb8afb7c628957b93612fcf20bb5bd3ae16/reports/statistics/2026-12-20-sana-feedback-exception-budget/README.md)
prices tags and a range check on the 512-row plan. The
local quota fits 1,511 wide contexts out of 4,608, at the
cost of the retained normalized prefix. At that tested
point the paid alternative meets a 900,000-tick first-tile
deadline and finishes earlier than the exact schedule.
For global overflow, the same 64 exceptions cost 262,144 B
whether consecutive or distributed. They finish in 2,676,569
or 2,925,183 model ticks, respectively. Only the consecutive
placement beats the exact 2,821,080-tick witness. These
are known placements in a static schedule. A runtime policy
must supply the grouping or pay to change the dependencies.

The [bounded packet replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ca6331253b4e9dab1a915489de5e8149a2527fea/reports/statistics/2026-12-20-sana-feedback-fifo/README.md)
uses only tags revealed at each save and keeps both GEMM and
consumer order. At 64 distributed exceptions, 48 KiB of staging
takes final export to 2,671,165 model ticks with the result-port
copies charged. At 256 and 512 exceptions a 96 KiB design still
beats exact. Local fallback finishes earlier at all three counts,
both without an early-tile deadline and at 900,000 ticks. With
the tested arena, that comparison favors local fallback. A DMA
queue remains relevant if a capacity or service constraint makes
local fallback unavailable while still permitting packet staging.

The [ordered-consumer replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/859c6d5c5c75a61182a22c1b4eb04ecaca906c17/reports/statistics/2026-12-20-sana-ordered-consumer/README.md)
checks all original row-completion streams beyond that cut. At
32 B/tick, complete K wins from 1,615 consumer ticks per row in the
independent unlimited-staging model. With charged shared staging,
a 1,696-tick consumer still favors K windows at 64 slots and favors
complete K at 96. Complete K with 96 slots reserves 537 KiB of total
result memory and finishes in 2,321,914 ticks. The two-slot windowed
plan reserves 1,733.5 KiB and takes 2,731,785 ticks. This is a joint
layout and storage choice at unchanged arithmetic for a hypothetical
ordered consumer. At the 81-tick comparison price, adding the receiver
does not change the best layout at either tested DMA rate.

The [shared-matrix receiver check](https://github.com/Vokerlee/tensor-inference-experiments/blob/8e48c05c7d458bf9ec1731da7e974f2d3a70ffff/reports/statistics/2026-12-20-sana-native-receiver/README.md)
uses the captured next SANA block through preparation of its
linear-attention operands. For the backing plan at 32 B/tick, the
realized K-window route takes 3,151,880 ticks. Complete K's fixed
DMA inventory alone takes 3,221,504 ticks even with unrestricted
overlap. Matching the witness requires removing at least 2,227,968
bytes from that inventory. One pass over normalized activations
accounts for 2,359,296 bytes, which identifies the scale a fused
layout would have to address. The bound assumes the chosen backing
and projection tiling. It leaves the score contraction and any
reduced-traffic alternatives open.

The [equal-retention replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/d7e610435b4f3bdb39bbc4a1c224a4bbead5e156/reports/statistics/2026-12-20-sana-retained-qkv/README.md)
lets all layouts keep normalized rows in the result arena and move
their rereads to the result port. The best timed complete-K
variant at 32 B/tick moves 10,381,824 bytes off DMA. Its minimum
DMA floor over the tested reservations, 2,891,024 ticks, still
exceeds the feasible 2,863,851-tick K-window calendar after both
layouts receive the same scheduling and retention options. This
rules out a reversal from overlap at the tested inventory.
Another layout could change the inventory or the operand cut.

The [repeated QKV codec replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/65c7efd497fc4cd5c8b8af38149fc1433377083b/reports/statistics/2026-12-20-sana-repeated-qkv-codec/README.md)
uses bit-exact 1,792 B fixture records in place of 2,304 B
raw rows, paying one encode and each still-required decode.
After retiming raw placement, the narrow streaming case
saves 83,929 modeled ticks, with 20,375 left under half-row
raw fallback. At wide DMA the dynamic fallback loses to raw
with the same set of resident rows. A fixed alternating
format mask gains 13,472 ticks there with a larger reservation
inside the same 2 MiB limit. This separates format choice
from placement and removes a proposed benefit of dynamic
selection on these schedules. The codec service rates and
normalized rows are a fixture, with physical sharing and
native next-block values still open.


The [shared argument-port replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/e7df96c5c2c7dfdcd3c0d117ce992bac65d9d077/reports/statistics/2026-12-20-sana-coupled-codec/README.md)
addresses the decoded rows and charges the same argument port
as RHS loads and matrix reads. At 32 B/tick, the 128-slot producer
queue preserves both first-tile and raw-skip deadlines and saves
86,938 modeled ticks against contiguous raw BF16. The two-slot
queue misses the raw-skip deadline. At 256 B/tick the mixed-format
schedule gains before normalization completes. With grouped DMA
there is no QKV-phase gain, and with contiguous transfers it is
slower after that boundary. Selection therefore needs the external
reader deadline and a phase-local service comparison as well as a
capacity check. The replay uses fixture codec costs and BF16 input
records, pending physical codec and bank validation.

The [LayerNorm-state replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/462c4253723600bf11ec347e06d9182dcaeae5f4/reports/statistics/2026-12-20-sana-qkv-stat-rematerialization/README.md)
keeps the original residual for its later skip reader and saves
the mandatory LayerNorm statistics to reconstruct the normalized rows
for QKV. Eight bytes per row suffice for bitwise reconstruction in the
declared arithmetic on twelve captured residual rows. In the complete
calendar, the prior family is faster at every tested peak result
capacity when the reconstruction pays shared vector service. The best
fused calendars take 2,926,138 and 1,283,808 ticks at 32 and 256 B/tick,
against 2,863,851 and 1,252,590 for the prior family. The control with
free reconstruction reverses both comparisons. Availability of a
sufficient representation, a feasible delivery path and the service
price along that path are separate requirements. The numerical
check uses controlled affine parameters. The calendars cover the K/Q/V
projections and the same rearrangement suffix through Q and K.

The [finite LayerNorm-to-QKV feeder](https://github.com/Vokerlee/tensor-inference-experiments/blob/a9bb7ffb002f2b20a5ecc1105309564fd3289fd0/reports/statistics/2026-12-20-sana-qkv-feeder-threshold/README.md)
prices two bounded staging slots and each normalized argument write.
The same optional pointwise engine serves the storage comparison.
At 32 B/tick DMA and 2 MiB of result storage, regeneration at 128
elements/tick finishes at 2,749,691 modeled ticks versus 2,800,358
for the strongest archived storage route, within both reader-availability
deadlines. Keeping the routing and moving all arithmetic back to
the shared vector resource gives 2,757,215 ticks. At the smaller arena,
restoring the avoided normalized write erases the timing benefit
over matched storage. At 256 B/tick, matched storage remains faster
even with a 256-element/tick reconstruction engine. This supports
an input-routing change in the narrow-DMA cut before considering
an additional arithmetic unit. It retains the same numerical
reconstruction contract and leaves concrete bank timing open.

The [addressed SANA feeder replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e99eff9257e45d93c9c33a1b0bc7ba2e5f6ab8c/reports/statistics/2026-12-20-sana-qkv-feeder-banks/README.md)
prices contention among exact LHS reads, weight programming, DMA
and the two staging slots. Both routes that store the original
operand in the addressed scratch lose to direct normalized storage.
A DMA-to-vector stream that writes only the final LHS tile saves
17,751 modeled ticks at 32 B/tick and 2 MiB of result storage,
while meeting the raw-export and first-QKV deadlines. The saving
holds with unified banks and with a separate RHS bank domain.
At 256 B/tick, the same stream finishes 6,428 ticks later than
matched static storage. This identifies the bypass path and its
bank reservation as architectural requirements instead of
crediting a reduction in live bytes alone.

The [SANA write-posting test](https://github.com/Vokerlee/tensor-inference-experiments/blob/8c92a8c4aad9de2b6b3c6ce0965f14bb2d57bede/reports/statistics/2026-12-21-sana-posted-operand-writes/README.md)
transfers the [write-side staging comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/39565d847e44a87bc0c84aeacb6ec8b472d656bf/reports/statistics/2026-12-21-wan-write-coalescing/README.md)
to an independent LayerNorm/QKV graph. The original separate-bank
calendars at DMA 32 B/tick can use one bank set and 4,064 B of posted
write payload while keeping their reader dates. Adjacent write bundles
do not reproduce that schedule. At 256 B/tick, 202 RHS commands per
tested separated-bank calendar cannot commit by their original
deadlines after the banks are merged, even with unlimited posting
capacity. This comparison separates capacity for queued writes from
service before their publication deadlines. It is a test of the
archived command calendar, with RTL cost and global retiming outside
the model.

The [wide-DMA RHS prefetch replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/66a9ccbe339272b6f3e9dd40635edf44076577f3/reports/statistics/2026-12-21-sana-rhs-early-prefetch/README.md)
permits earlier weight production after the preceding address owner
retires. For the faster frozen separate-bank calendar, the first two
RHS publications need 256 full-width write ticks and the merged
bank set offers 130 before their common deadline. Free beat-level
scheduling and immediately available addresses do not close this
prefix. Giving all 54 first-address blocks outside the QKV phase
leaves a 114-tick deficit in a later address-reuse window. One
feasible optimistic relocation after that prefill reserves 5,308,416 B
for weights, exceeding the entire 2 MiB argument allocation. This
distinguishes inability to meet the early service window from
inability to hold later overlapping weight instances. Retiming the
reader commands remains outside this fixed-calendar comparison.

The [linear-attention head replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f52eab5073f2bb4df3e6c229476cbe715dd688d0/reports/statistics/2026-12-20-sana-linear-heads/README.md)
uses the same SANA geometry at the next product. Each head occupies
K32/N33 including its quotient denominator. Splitting a head across
blocks reduces the BF16 count from 12 to 11 packets per query row.
Shared query, result and vector service can reverse the packet
ranking. On the two wider backing profiles, unmoved FP8 conversion
alone exceeds the best BF16 triple calendar. At narrow backing the
preformatted FP8 path with an optimistic observer leaves only
282 ticks against the best shared-resource BF16 route, with fallback
still unpaid. On one controlled outlier family, centering the
quotient error at a score-derived pivot certifies 88 of 96 FP8
queries where an unsigned bound certifies zero. None of these
controlled inputs is a native SANA attention capture. Compare the
physical alternative of [partitioned head cores](../literature/papers/2026-wu-plena.md)
at equal operand and result bandwidth.

The [centered-score replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/3ab8e4654f477ae185f7fd7fc132d3d1c64a2e3d/reports/statistics/2026-12-20-sana-centered-score/README.md)
changes what is encoded as well as what is observed. On held
smooth score fixtures, centering the numerator raises FP8
acceptance from 15 to 96 of 96 queries. A conservative six-byte
summary carried by the query producer certifies 72 of those 96.
On archived post-softmax P/V rows, value centering lowers the
pass count from 42 to 39 of 48 under the quantized-mass divisor.
At narrow backing, the preformatted FP8 calendar grants fused
restoration and free upstream summary computation. Its shared
consumer still takes 116,414 ticks versus 109,840 for BF16,
before any fallback. This locates an accuracy benefit without
an established speed benefit for the tested interface.

The [output-bias replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/0dd966dd531de3ff2be41b1daf20e2e58d7c0ab5/reports/statistics/2026-12-20-sana-projection-bias/README.md)
extends that cut through the SANA output projection. An RHS-resident
prepass computes the dynamic center contribution with no second
backing weight load. At narrow DMA it adds 72 model ticks to the
projection while increasing on-array programming. The preapproved
centered route conditionally finishes both cuts in 531,579 ticks
against 541,328 for BF16. The forwarded accuracy guard moves that
total to 547,974 ticks before any fallback. The mixed replay requires
the same center in both width choices and a query-dependent epsilon
term. The archived normalized P/V control confirms that crossing the
cast changes finite results even at unit mass. Its projection weights
are controlled fixtures. See [TransformerLens](../literature/papers/2022-nanda-transformerlens-value-bias.md)
for the checkpoint-constant predecessor.

The [late denominator comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/7764d7376825568866d5660549b4b8904901018e/reports/statistics/2026-12-20-sana-late-denominator/README.md)
checks whether moving the decision after the narrow GEMM buys enough new
information to justify retaining exact inputs. The late denominator plus
numerator peak accepts 95 of 96 held outlier queries against 78 of 96
for the early bound. The modeled two-cut calendar can beat static BF16
for that family with already-backed inputs and an unpriced gate.
Mixed heads lose even under oracle selection with the scheduled separate
retry. A fresh exact shadow raises the modeled floor to 560,345 ticks
against 541,328 for BF16. In archived P/V, the coded-row sum already
provides the denominator at encoding, showing that the dependency itself
determines whether late observation adds evidence.

The [FP32 accumulator comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/2d7690de5b0a0bc2b7a909cbc3e4887db8e96f22/reports/statistics/2026-12-20-pooled-accumulator-tail/README.md) supplies the complementary
control. Pooling fourth-word exceptions ties fixed per-panel tail
placement with known eligibility in the original LTX cases.
Staggering changes backing traffic under a smaller pool while peak
fast capacity stays the same. Exact decode permits a layout choice.
The dependency and bank schedule determine whether it changes the
required capacity or the completion boundary.

## From a local precision budget to a task receiver

The [priced rank-selector replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/74f7d1b28456d6321de1ef65c0d92dbfb5ccc14a/reports/statistics/2026-12-20-topk-packet-service/README.md)
adds an eager packet policy to the exact streaming control at equal
selection and ingress capacity. When the source can stall, the tight
split-port profile favors deferred selection on 265/300 classifier
rows and 58/100 independent gallery queries. No deferred row sustains
that profile's backpressure-free two-tick source cadence. At a 24-tick
cadence it finishes earlier on 51/300 classifier rows and 10/100
gallery queries when stalls are allowed. The bounded fallback also
adds delay on the flat-cell fixture at the same exact answer and
selection capacity. The packet experiment explains when moving FP32
comparisons off the arrival path changes time and when it only adds
work after the final score. Its rates are declared scenario parameters.

The [global top-five cutoff replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7773129f077c4e2e456637f0631faf5de984b00d/reports/statistics/2026-12-20-topk-global-cutoff/README.md)
removes the artificial parity requests. With one global comparator,
exact comparisons at the current coarse cutoff preserve the original
ranking and FP32 bits. At the fixed paced profile, the charged
causal cutoff restores ingress pace beyond either eager comparator on
23 archived classifier rows. It keeps pace on 299 of 300, while the
existing bounded selector covers all 300. A free hint of the final
coarse cutoff changes the optimistic policy's completion on only two
of 400 classifier and gallery cases. The result uses packet-local
observations as the main decision input. It leaves the implementation
cost of the coarse path and comparison between score producers open.

The [gallery producer admission test](https://github.com/Vokerlee/tensor-inference-experiments/blob/6d8525e85724a0c908cd87db1df4e96a7c8e379a/reports/statistics/2026-12-21-gallery-topk-panel-admission/README.md)
uses the task's original exact ranking and ordered class vote. A
live cutoff derived from completed panels and the remaining dot-product
bound cancels 105 of 4,800 N128 issues under the best tested fixed
gallery order. Charging the observation removes the gain for all
queries. Even giving the final cutoff in advance and packing surviving
16-column strips for free saves at most 56 modeled ticks on a query,
while the partial-score scan alone needs 59 at the stated rate.
The result distinguishes a native receiver signal that establishes
which output is needed from the early proof required to avoid issuing
that output's competitors. It applies to a single-query dense engine
and the tested bounds and service rates.

The [exact ranking replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fa19defc79cf659a633aa4bf36d87b4aa613e353/reports/statistics/2026-12-20-topk-feedback/README.md)
tests score order and delivery of the original FP32 values. When a
separate branch already needs an INT8 score stream, unequal monotone
codes determine pairwise order. Exact values still resolve positions in
a common cell. For the controlled late queries over two supports,
a bounded deferred selector uses 3,394 FP32 comparisons across 300
archived ConvNeXt rows, compared with 26,022 for the code-first exact
streaming heap. Both match the required outputs and fit a 256 B slot.
The exact streaming heap needs 60 B of selection state; the deferred
selector can use the full slot. On the flat-cell stress, an unbounded
selector needs 6,010 B. The bounded one rebuilds the exact heaps before
exceeding its allocation. These are comparison and storage counts.
A speed benefit requires a priced early comparison service, a distinct
coarse stream and enough time after the last result packet for refinement.

The [protected convolution join](https://github.com/Vokerlee/tensor-inference-experiments/blob/74d920a8484ea1a7126894ba2ff241e12ae92a56/reports/statistics/2026-12-20-conv-protected-vector-join/README.md)
prices the same nonlinear receiver as the signed-interval replay.
One exact initial tile, a resident input limit and a fixed
accumulator charge constrain the remaining choice. In the paired
LTX-256 sum control at the light observer price, the same early
boundary completes in 519 and 535 model slots, against 540 for
the strongest common static physical sequence. The scalar bound
under the same schedule gives 543 and 541. The models also
charge two input rereads. A literal traversal of both operand
views removes all tested advantages despite headroom in the
numerical oracle. A separate join reservation admits Winograd
again and strengthens the static comparison. This result uses a
controlled receiver and a modeled observer price.

The [exact second-reader replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/914843eb23fa83bfbce6569fb5f3e0303f22c976/reports/statistics/2026-12-20-attention-late-reader/README.md)
uses two archived P/V path pairs and a controlled mandatory read of
the original BF16 probability rows after both returns. At 4 KiB
the first common preparation must release an unpinned row.
Pinning both makes even the fixed routes infeasible. A shared
4,160 B arena restores the protected 741/862-tick path in the
compatible pair. The equal-budget split into 4 KiB and a 64 B
tail region takes 743/863 at 32 B/tick of tail read service and
781/889 at 4 B/tick. The incompatible pair still needs an earlier
decision under both layouts. The second reader is a controlled
delivery contract, with no native backward or QK timing.

The [certified static P/V fallback comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/f12ee674d38a6b0afa3972224bc3a330ac1b4f4e/reports/statistics/2026-12-20-attention-static-guards/README.md)
allows the compiler to choose separate certified partitions for
each row. For case 21 a static recipe shared across two same-head
pairs completes in 741 modeled ticks in the unified arena, matching
the previous protected acceptance. The other pair can be specialized
to 608 ticks if its certified choice is available before scheduling.
With a common prefix and a paid full-probability scan, the earliest
refusal compatible with strictly faster acceptance is 835 ticks,
with acceptance at 702. The equal-capacity split arena has the
same 94-tick refusal cost and 39-tick accepted saving relative
to its own static common recipe. Both late readers still need
their unchanged probability rows. This distinguishes value before
layout commitment from value after paying for disclosure.

The [P/V prefetch follow-up](https://github.com/Vokerlee/tensor-inference-experiments/blob/928792883e3908239776a556aa8a419a5a53627c/reports/statistics/2026-12-20-attention-common-panel-prefetch/README.md)
allows one independently timed value-panel transfer on the
existing link and charges the same action to every static
recipe. Prefetching a later panel used by both continuations
does not protect the fastest refusal. Instead the compiler
starts the incumbent's next BF16 panel while the full scan
runs. Its data are discarded on acceptance. Refusal reproduces
the incumbent schedule, and acceptance ends five ticks earlier
in both arenas, at 733/738 and 734/739 ticks respectively.
Both exact late readers retain the same source reservation.
This provides a positive witness for a prefix that protects
refusal at a paid cost to acceptance. Its observed gain is
under one percent of this archived cut.

The [fallback-first P/V transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/50a074407f573597ed734df3626618f9a0cf8a52/reports/statistics/2026-12-20-attention-fallback-prefetch-transfer/README.md)
freezes the strongest certified common prefix and holds the 130-tick
decision time on three additional heads. The calibration recipe
fails certification for all six held pairs. Locally certified
alternatives still beat the incumbent on three pairs in both layouts
when granted as a recipe-selection ceiling. Two improvements are
133–134 ticks and the third is 12, at the same refusal deadline.
The incumbent prefetch occupies the link until tick 161, leaving 31
more ticks for the decision within these witness prefixes. This
transfers the schedule rule while leaving timely local recipe
certification and selection open.

The [runtime certification replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5bde1e243a952f6663e051ac515963143154853a/reports/statistics/2026-12-20-attention-runtime-certificate/README.md)
builds the faster recipe menu from the frozen prefix and schedule alone.
With archived V descriptors available at the gate, the compact one-pass
P certificate preserves the conditional 873-to-739-tick gain on one
of the two held positive pairs. Its 24-bit counters refuse the other.
Sharing repeated interval moments still gives a choice at tick 231
and needs 150 B against tick 161 and 44 B of source slack. The
mandatory value reads also omit 773 rows needed for the descriptors on
the positive cases. This separates numerical acceptance, observation
service and descriptor availability on the same prefix. The replay
rejects this implementation at the fixed layout. A producer-side
descriptor or a smaller menu requires its own causal and resource check.

The [attention reader-support replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fefea0260a65be8898048de4dfa38010146bd914/reports/statistics/2026-12-20-attention-rank-reader-retention/README.md)
checks all 144 DINOv3 head cases from one image at two resolutions.
Panel-sized exact zero supports appear only in the first block
on the four observed queries per head. At 512 the conditional
retention peak falls from 263,424 B to 98,304–163,840 B when
normalized P is available at the priced publication cadence.
Ideal eager dense placement instead uses 66,560 B, including
four accumulator vectors, under the same arrival and scan
conventions. This separates exact absence of a reader from
the value of retaining data for later. The sparse top-k control
has genuine input-dependent support but generally changes the
dense operand contract. Full query coverage, normalization
availability and the QK/PV matrix-service conflict remain open.

The [shared-matrix zero-release replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/49101a5b9b1862dcb256d0b14ee1f20bf6b8b7ec/reports/statistics/2026-12-20-attention-shared-zero-release/README.md)
prices QK, the full normalization barrier, P/V consumption and
identical argument staging. On paced V landing with one shared
read/write port, V reads cannot interrupt the source. When QK
overlaps landing, an exact zero flag can retire the unused value
storage during that waiting interval. At two argument slots the
six sampled 512-pixel heads need 66,562–133,378 B in the value arena
against 264,448 B for the fixed route and finish earlier. Elastic
production removes the capacity benefit, and delaying QK until
after landing removes it even when skipping zero products reduces
service. This distinguishes a forced storage interval from the
availability of an exact absence signal. The placement depends on
controlled source phases and four sampled readers, with no measured
native scheduling guarantee.

The [paid value-projection replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/efdfc175b154a659af9991f03dd61b2fda498dfc/reports/statistics/2026-12-20-attention-paid-value-source/README.md)
makes V output depend on the modeled QKV projection. Packed
K/V then completes before the first exact zero flag, so the
flag no longer lowers the packed storage peak. With split
projection and a 33,794 B local K/V limit, the fastest tested
fixed route takes 68,008 ticks without backing. The guarded
late route projects 128–512 of the 1,029 value rows and
takes 38,824–51,251 ticks under the same limit. The unconstrained
packed route is faster at 295,936 B. Adding a sibling that
requires exact original V restores all projection work and
raises the split peak to 264,450 B. This moves the useful
decision from retiring produced values to avoiding a
producer for which no reader remains. The four-query
scope and modeled issue prices limit the application.

The [query-cohort reuse replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5866a564d216269b2154acb5033aa1c7a369201b/reports/statistics/2026-12-20-attention-cohort-value-reuse/README.md)
splits the four sampled queries into two ordered groups.
Reusing only the first group's support changes a later exact
product in 40 of 864 orders. In the 512 first-block cases,
a two-panel 65,536 B reservation can avoid repeating projection
for every sampled split. In later blocks at the same cap,
768–896 rows must be projected again even with the support
intersection known retrospectively, under this fixed cohort
order. The missing coverage of the full head still limits
native application. The comparison isolates storage and
repeated producer work from any claimed matrix finish time.

The [P/V ingress deadline replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f189a912bfbf1d4ec8fb0358a19f7583c1e9a98a/reports/statistics/2026-12-20-attention-ingress-deadline/README.md)
checks every certified accepting partition pair against the
fastest refusal routes in the finite archived menu. In the unified
and split arenas, the sole useful pair requires a decision by
tick 36 and attains 608/741 or 609/742 ticks. The final probabilities
arrive at tick 33. At 64 values per tick, granting each packet's
scale ahead of ingress moves the lane-service bound to tick 34.
Waiting for the observed packet maximum moves it to tick 41
even before final arithmetic. The archived moment certificate
still distinguishes the pair using a conservative source mass
derived from the arriving BF16 values. This isolates an earlier
scale or redesigned moment computation as a requirement for the
protected schedule. The replay does not establish a hardware
observer at that rate.

The [one-pass scale-envelope replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/4daa59d02bb5ae3cfe400c3278e685b1be6f453f/reports/statistics/2026-12-20-attention-scale-envelope/README.md)
uses the public probability cap of one while the actual packet
maximum is unresolved. A decoded normal value at the cap scale
has the same residual at the remaining finer scales. Other lanes
contribute an interval to the signed moments. The resulting bound
on the distinct accepted row is 97.92% of its budget, against
97.59% with the final scale. Outward rounding to a 30 B set of
counters preserves both accept and refuse outcomes. The independent
head already fails the known-scale certificate and also refuses
under the one-pass bound. The numerical result removes the second
scale-dependent pass from the gate's dependency graph. Achievable
64-lane service, accumulator turnover and at most two final ticks
still need an implementation account.

The [packet finalization replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/8bd18c57b528605036d6dff7ff6adcd5205f3c92/reports/statistics/2026-12-20-attention-finalization/README.md)
uses an outward-rounded square comparison against the remaining
budget after the earlier packets. This preserves the accepted pair
and the two refusals. Grouping the last two roots with fixed weights
loses the accepted certificate. Charging packet turnover and early
root payloads gives a 44 B and tick-36 witness when both rows have
one-tick preparation and simultaneous comparison, and the closing
counters can be read directly as the next packet starts. With a
snapshot it needs 48 B. The accepted normalized comparison consumes
at most 42 bits on the tested pair. This identifies a concrete
finalizer service contract for the modeled P/V choice. It does
not verify the clock cost of satisfying that contract.

The [held-head finalizer replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/252888368f8fe8e2fa54a00b6ae008e9a4823948/reports/statistics/2026-12-20-attention-finalizer-transfer/README.md)
freezes the timing and arithmetic across five further heads.
On two of them every captured pair admits the fast static
recipe. On the other three no pair admits the proposed fast
recipe. All 11 refused held rows already fail the original
numerical certificate, while their measured matched P/V
replacement errors are at most 46.5% of the budget. The
finalizer therefore preserves the finite decisions, but the
protected choice has a demonstrated time advantage only on the
design head. Further evidence would need a more informative
receiving certificate together with a static baseline granted
the same numerical information.

The [paired receiver transport replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/6707d363675c78b4c9c5c4852eb0877ba1a5f5e8/reports/statistics/2026-12-20-attention-receiver-contract/README.md)
keeps the original 1/64 signed P/V allowance on 48 archived rows.
Requiring only each window's exact original mass adds 672 B to the
causal plan's 74,400 B. Known exact support on even blocks raises
traffic to 116,520 B, below the 135,168 B wide control. A late
choice between even and odd support requires both sets at the
delivery cut. With literal exact payloads on one link and no
subsequent reread, the best shared or per-row strategy then
ties wide. This is a format exclusion for a transport objective,
under explicitly constructed sibling contracts.

The [paid mass-reader calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/e50162a24b8b8a56eb7b3e93b6824dd480b6da9a/reports/statistics/2026-12-20-attention-mass-calendar/README.md)
adds QK, normalization, finite window slots, shared transport and
P/V issue. At 32 B/tick with two slots, static masks fitted to
realized P/V errors take 2,940 summed model ticks. A scalar
observer with a per-head bypass takes 2,934. The six-tick gain
comes from one head, with one query three ticks slower.
At 256 B/tick the signed oracle ties wide on every row.
This limits the application to a narrow probability link and
a time objective that tolerates the paid fallback. The supported
strongest static calibration uses one capture per query site.

The [exact late-query state comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/cecf5a3db3ce2d093043dd38d10f7f63857578b6/reports/statistics/2026-12-20-attention-late-summary-state/README.md)
separates uncertainty about which sum is requested from
uncertainty about which original values must be delivered.
Two aligned parity sums occupy 32 B on all archived heads.
An arbitrary block mass needs 64 or 160 B. Adding a reader
of exact even blocks raises the late reservation to 800 or
2,336 B. Direct destination placement meets both modeled
deadlines on all heads. The paid persistent-copy comparison
misses at least one deadline on every head. Constructed swaps
on seven heads preserve the selected P/V allowance, the
narrow codes and the exact summary while changing original
elements. The representation is sufficient for the declared
sums and insufficient for literal recovery. These are known
consumer contracts and isolated archived row calendars.

The [deferred exact replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/1116358627c93c7d5df26c2833d02b0795b50e70/reports/statistics/2026-12-20-attention-deferred-exact/README.md)
allows a single late reread over the same transport link. Even
with optimistic packing, a one-tick request requires at least
12 retained 256-byte blocks and eight ticks of lead for a strict
transport win. The previously selected masks give no wins
at that request price. A new exhaustive query-0 selection attains
one tick of lead over wide on four of twelve rows. Six of twelve
eligible held rows pass the certificate and keep that margin with
the frozen choices. This bounds the price of an alternative
to moving the union of possible exact reads before disclosure.

The [seen-mass comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/b7ab4c200200eec90e51b9e7caf592dde9362f21/reports/statistics/2026-12-20-attention-prefix-mass/README.md) builds a causal
certificate for the archived probability and value operands using a
16-bit outward interval state. A [comparison of exact optima](https://github.com/Vokerlee/tensor-inference-experiments/blob/129f78d91b6f7aad314627f33877309f687cfff8/reports/statistics/2026-12-20-attention-mass-oracles/README.md)
separates the constraint imposed by future mass from the order picked
by a greedy selector. This uses recorded post-softmax values, with
no native logit arrival evidence. The [packet comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/d52704e5a31e9533165531e2f6ae33d1101b8610/reports/statistics/2026-12-20-attention-window-packets/README.md)
holds one K256 window per selector. Ranking masks by compatible
physical packets saves four packets against ranking by logical bits.
A further mass signal saves another four before observation cost.
The experiment does not provide a mixed-format matrix command.

The [separate recognition archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/54a0f4b235bd441505b96b76c5d0e904066a38b4/reports/statistics/2026-12-20-attention-task-receiver/README.md) uses frozen DINOv3
descriptors and a fixed 5-neighbor classifier. A class vote can remain
the same even when the neighbor set changes. A tied vote can also
change when the set stays fixed and the order changes. In the
[common-descriptor model](https://github.com/Vokerlee/tensor-inference-experiments/blob/6b6ebb5070599fb2ac022f24be1fa6dae7bf39ae/reports/statistics/2026-12-20-attention-task-shared-error/README.md), a spherical cap and
pairwise constraints raise the uniform INT8 class certificates from
25 to 48 out of 100 queries using the same late error radius. They
certify at most three queries in each tested INT4 policy. One
additional oracle projection does not add a certificate. Both
descriptors are needed to measure the supplied radius. This is a
task-level receiver test with no causal precision selector, and it
does not measure recognition changes from the PV packet policies.

## Panel order

[Finite gate intervals](../notes/others/foundations/finite-gated-receiver-intervals.pdf)
and [early reference information](../notes/others/foundations/reorder-and-early-reference-credit.pdf)
motivate the [SANA order comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-sana-finite-order/README.md).
The [single-panel control](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-sana-single-panel-and-centered-receiver/README.md)
matches gate-first selection with fixed panel 3. This is a practical
control for order selection. The repeated basis matrix in the
[order theorem](results.md#order) has different hypotheses.

## Shared activations

The [late panel theorem](results.md#optimal-memory) isolates an external
choice between two norm tests on a shared input. It predicts a penalty
when the relevant summaries can vary independently along the stream.
For a real trace, first check whether the request is still unknown when
storage is released and whether both alternatives remain possible.
The following gradient comparison changes the request and input domain.
It illustrates the timing question without validating the asymptotic law.

The [Wan preparation-deadline comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/8a0d8cebf40998273389113f942961532d697277/reports/statistics/2026-12-20-wan-history-preparation/README.md)
tests the time between two readers as well as the settled packet size.
At 13 KiB and 32 B/tick, exponent-packed history preserves either late
request in all 12 windows with 246–510 ticks of causal preparation.
If the raw operand's final contributions can issue early, a one-panel
control can instead retain two request-specific FP32 states in the same
arena after 152 ticks. This requires known K order, weight readiness
and available matrix service. Additional output panels and readers
change the result-side state and can invalidate last-read release.
Overlapping late reads and decode also removes an apparent need for
early command knowledge in the 128 B/tick control. The configured
arrival and release times set the scope of these comparisons.

The [32-panel LTX transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/4a1ef30768697746e30646fd37fef416135b0825/reports/statistics/2026-12-20-ltx-panel-retention-cut/README.md)
uses the actual FFN and projection shapes. Completing a K prefix
early has to preserve 16 KiB of FP32 state for one requested format
or 32 KiB for both. In the shared-arena control those states cost
more than the entire available input prefix. With a separate result
store the cut can fit, but the modeled RHS preparation bound exceeds
both packing and backing the source. This distinguishes the final
reader of an operand from the first output panel that finishes
reading it. A bitwise check preserves the archived FP32 results when
K order is retained within each panel and panel order changes.

[Two uses of an activation](../notes/supporting/shared-activation-forward-backward.pdf)
connects a forward matrix product to a later gradient request.
The [constructed loss](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-shared-activation-late-gradient/README.md)
defines that request. The [release comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-shared-activation-hint-release/README.md)
prices when a one-bit hint arrives. In the [transfer test](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/statistics/2026-12-18-shared-activation-hint-transfer/README.md),
each frozen policy satisfies every query on only one of eight held cohorts
per loss. All cohorts share a capture. A native training trace would be a
different test.

The [static stripe comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/1eb0dde56018c42bf6b2a22dae5f69b61216c153/reports/statistics/2026-12-20-gradient-stripe-retention/README.md)
broadens the compiler's menu after the exact forward read. It can
preserve a K256 feature stripe even when neighboring stripes in the
same rows are encoded. A common static layout matches the repriced
one-bit policy at 55,440 B and 6,084 serialized activation ticks. The
best whole-row control uses 58,488 B and 5,838 ticks. Forcing both
readers to consume the late reconstruction violates the exact FC2
contract. The minimum-capacity layout fitted only on the first cohort
still passes 80 of 112 held queries. This separates three requirements
in the same graph: preserve the first consumer, find the action
granularity for later storage, and establish what the unknown reader
will tolerate. The common layout is selected with hindsight over
the acquired cohorts.

The [receiver-family certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/82cbb39a2a9165021c93562c8ed7d472ca4031bc/reports/statistics/2026-12-20-gradient-receiver-certificate/README.md)
checks the same tolerances for whole sets of late requests. The
55,440 B layout passes all scalar mixtures of the two loss templates
on every specified support in the acquired cohorts. Arbitrary
coefficients within an undisclosed support require all 36 stripes
exact in each held cohort, with a durable lower bound of 73,728 B
for this BF16/INT8 menu. Four-row principal submatrices certify the
obstruction independently of a hardware schedule. If the receiver
announces one of the six sparse supports before group 10 lands, a
separate exact placement can meet the 58,584 B arena by ceasing to
retain groups with no late reader. Permitting dense support removes
this worst-case saving. The archive verifies the conditional
retention requirements and does not provide a native support signal.

The [row-projection comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/f8a9f99a3ed419dc15df31d603f2ba5c3bd97709/reports/statistics/2026-12-20-gradient-projection-retention/README.md)
tests whether the two-template contract offers a smaller representation
for the same late matrix reader. The dimension of the request span alone does not determine the rank
of the individual requests.
Both templates have rank 48 on the archived cohorts. Under the
58,584 B activation limit the tested FP32 projection fits at rank 16
and fails all 16 held queries after either final rounding. The
55,440 B static stripe layout passes all 16 checks. Even an optimal
rank-16 reconstruction of the normalized pair of pre-round
responses exceeds the common tolerance in every held cohort.
The reduced K dimension would still occupy one K128 group. The
result rules out this representation for the compared loss family.
It leaves the separate case of an early-known low-rank row space or
a timely disclosed sparse support.

The [reversible retention comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/60efa12120b6338249b5bcaa8f75f03781f27b70/reports/statistics/2026-12-20-gradient-reversible-retention/README.md)
preserves the full BF16 operand of the arbitrary late reader.
Repacking in late-panel slabs lowers settled storage to 56,608 B
on the primary capture. The best tested live peak with the optimistic
fused gather is 59,621 B, above the 58,584 B arena. The arrival of the
next exact source group and its conversion destination are decisive.
A second captured ConvNeXt block with a derived GRN activation shows
the same limitation. The least-cost exact static backing control
retains 55,296 B locally and uses 6,336 modeled activation-service
ticks under the stated rates. Both modeled fused slabs cost more.
This locates the possible design change at the producer's landing
and last-read boundary.

The [streamed producer comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/ed213aeb59508aa3838d1e3df08ceca5618b30d8/reports/statistics/2026-12-20-gradient-streamed-landing/README.md)
changes that boundary. One K128 slice of two rows can retire after
the exact early read while an eight-row slab remains open. K-major
retains the per-row reduction order and charges 245,760 B of FP32
feedback in separate result SRAM. It programs six early RHS blocks
instead of the 144 of row-major traversal. The packed exact layout
peaks at 57,664 B without backing. It reaches 10,860 model ticks
against 12,268 for the best tested exact raw spill at 4 B/tick, with
the same two-slot ingress allowance. At 8 B/tick and above the raw
control is faster. This is a feasible modeled dataflow conditional
on the post-statistic producer providing feature order. It ties
representation capacity to the early matrix traversal and the
backing rate needed to justify it.

The [shared result-port comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/aa4f5dbc7c27504fd4d2dfa855692e35e74aa72f/reports/statistics/2026-12-20-gradient-result-port/README.md)
checks whether 15 KiB of spare result SRAM can hold the displaced
raw packets. With direct moves and 256 B/tick of aggregate result
service, the raw plan takes 6,872 ticks against 10,860 for packing.
At 32 B/tick, the raw result-port workload alone takes 21,696
ticks, above the feasible 21,632 for packing. The DMA-backed
raw control takes 21,804 there and wins at 16 B/tick. The
absolute capacity fits in each case. Its addressability and
service cost govern the feasible choice. The direct-move route
requires an activation-to-result and a result-to-argument path
with enough service after contention. Its lead at 256 B/tick
tolerates up to 3,987 ticks of additional serialized work in the
same order. This quantifies a condition to check on a device.

The [addressed bidirectional replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/064e4640d565ed539b258e70666b4d8559f3d136/reports/statistics/2026-12-20-gradient-addressed-bridge/README.md)
audits the addresses and holds both SRAM endpoints during each move.
At 256 B/tick result service, the resident exact BF16 plan first
beats the stronger 8,868-tick packing control at an effective
10 B/tick transfer width in the tested integer range. At 16 and
64 B/tick it completes at 7,664 and 6,478 model ticks. At 8 B/tick
it advances the first gradient by 115 ticks and delays the final
gradient by 530. The 32 B/tick result port alone excludes a final
win. This gives a concrete endpoint and service contract with
a different decision for first and final output deadlines.

The [paired FC2 backward replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/eed52fe6aec1471e6e37299ce659106ee89cceb3/reports/statistics/2026-12-20-convnext-dual-backward/README.md)
adds the input gradient as a second consumer of the same upstream
gradient. With one matrix context, a change from weight to input
gradient and back pays another dense programming command. At
256 B/tick result service and 16 B/tick move, the addressed plan
completes both gradients in 10,686 rather than 12,152 ticks while
preserving forward finish and both first-gradient deadlines.
The two captured activation inputs give the same selected times.
At 32 B/tick result service, backing edges out packing and the
addressed bridge loses. The paired calendar covers this FC2 cut
and leaves the latency of the other training stages open.

The [overlapping-cohort replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/b7a822a90904090fc57c1ac7e83f9ad79cd5f249/reports/statistics/2026-12-20-convnext-overlapping-retention/README.md)
makes both activation lifetimes cross the same backward fence.
Even the two packed representations need 113,216 B before
scratch in a 58,584 B activation arena. With DMA at 4 B/tick
and wide results, moving raw overflow to the result arena
takes 27,844 modeled ticks against 50,726 for the best tested
backing route with packed overflow. With narrow results, the
winning split keeps the later backward cohort packed locally.
At DMA 16 B/tick the backed raw route wins both result profiles.
The scope is two captured cohorts under a controlled pair of
release times.

The [commitment replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f012c3c8adfb58ca78c5857f1d763de971316494/reports/statistics/2026-12-20-convnext-order-commitment/README.md)
requires one placement to work before the backward order is known.
It preserves the 27,844-tick wide-port result for both release
orders. The committed hybrid at narrow result service and slow
DMA finishes in 58,135 ticks against 60,521 for backing, with
all individual forward and gradient deadlines preserved.
Knowing the release order can save only another 179 ticks in
the tested menu. This bounds the observed value of early order
information for these resources and two cohorts.

The [held gradient placement check](https://github.com/Vokerlee/tensor-inference-experiments/blob/6f9f7ec4ee4a91ee00b86a54d9a8f4a9d7eb4c84/reports/statistics/2026-12-20-graph-choice-port-transfer/README.md)
writes the choice as a check of quality availability, named
memory budgets and a site's output deadlines. Orders taken
from two other result-port rates give an exact packing witness
at the held 64 B/tick rate. It matches the strongest newly
scheduled static control on both inputs at 11,841 model ticks.
Minimizing issued command bytes instead selects a direct
storage move that delays both the forward result and the first
gradient. Minimizing the first-gradient time happens to give
the same packing choice on these cases. The same guard rejects
a known P/V plan with late refusal or late disclosure. The
ConvNeXt result verifies a transferred exact decision on the
given reader graph and supplies no gain over a fresh static
search on the held profile.

The [coupled SANA endpoint replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5475925b5754f2414a2256b992870dbcd1caf57b/reports/statistics/2026-12-20-sana-qkv-coupled-transfer/README.md)
applies this reservation to exact BF16 QKV with a separate
raw skip. At wide DMA and a wide bridge, backing finishes in
1,243,549 model ticks against 1,249,373 for the best retained
route. Holding upstream order and quota fixed yields equal
normalization-ready times, followed by a 5,587-tick penalty
for the retained route. With narrow DMA and a wide bridge
the 7,417-tick final gain falls to 3,393 ticks when both the
raw skip and row-zero QKV must meet the backed deadlines.
The comparison transfers the endpoint method and bounds the
value of the same architectural feature on a different graph.

The [post-fence SANA placement replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7c5db1a08f440c9041a0ff24b21a98de763accf8/reports/statistics/2026-12-20-sana-post-fence-placement/README.md)
uses result addresses released after the backed normalization
prefix. Those addresses hold six exact QKV input tiles while
the repeated weight groups consume them. At DMA 32 B/tick and
a 256 B/tick move link, the final export moves from 2,855,035
to 2,676,091 modeled ticks with the same peak memory and the
same raw skip deadline. The first complete row-zero projection
also arrives earlier. Serializing the fill and reducing the
move link to 64 B/tick leaves a 68,352-tick gain. At wide DMA
the backed control still wins. The useful change is a placement
after the last reader of the producer scratch. A reservation
throughout the producer phase would hide most of that space.

The [repeated-request replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/13905502baeee90f0086c88b199386c5ea0ef54a/reports/statistics/2026-12-20-sana-post-fence-bursts/README.md)
chooses the same tiles from their known access counts before
exposing the request phase. At 256 B/tick the placement keeps
both deadlines and saves at least 130,048 ticks against the
matched backed schedule at the largest tested burst size.
At 64 B/tick eight 44,609-tick requests produce a first-output
miss of 2,688 ticks in one sampled phase, even though final
export is earlier than the paired backed schedule in every
phase. An isolated request of that size fits the 46,464-tick
margin. This is a distinction between selecting a payload from
known reuse and admitting that placement under a repeated
service and output-deadline contract.

The [post-fence packet replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fc0ec95f8167f1b708172a8ad1bf14825bbb8c62/reports/statistics/2026-12-20-sana-post-fence-codec/README.md)
prices a nine-tick per-row codec with bounded staging and
the original background start limit. At 64 B/tick, the
pipelined codec protects both outputs in all eight phases
for the packed fixture and for a raw fallback on every
eighth row. A fully raw tile still fits the same reservation,
but the entirely raw workload misses the first deadline by
13,238 ticks in one sampled phase. A sequential decoder also
loses protection. The result isolates a timing condition for
using the exact representation. Admission cannot rely on its
worst-case storage bound alone.

The [composed SANA attention replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/8f7d67a17a9e64e73f9a94a502d93f016d64b470/reports/statistics/2026-12-20-sana-attention-consumer/README.md)
feeds QKV tiles into head-wise global K/V reduction, query
projections and the quotient on the same machine model. At
narrow DMA the selected placement completes final attention
output at 3,342,260 rather than 3,525,812 ticks while preserving
the original first-QKV and raw skip deadlines. The first
three-head result can arrive before the full QKV export.
Open overlap goes faster but misses the original first-QKV
deadline. The forced retained route loses at wide DMA. The
composed cut ends before the attention output projection.

The [projection and skip replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fa694d39b3f1c9e18c22acf31630857713969bc5/reports/statistics/2026-12-20-sana-attention-output/README.md)
extends that cut under a conservative single matrix context.
At narrow DMA the fenced output projection retains the upstream
placement advantage, with final residual output at 4,083,199
rather than 4,265,855 modeled ticks. Starting K128 blocks from
partial head groups can deliver the first projected tile earlier,
but retaining and reloading FP32 state and loading the output
weights twice cost final time at that rate. At wide DMA the
same strategy benefits the backed plan under the original
QKV deadline, while the first complete quotient arrives
2,944 ticks later than with the projection fence. The first
quotient and first projected tile are distinct output contracts.

The [output feedback lease replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
transfers last-read reuse from one ConvNeXt state to nine
overlapping SANA panel states. The exact workspace drops from
336 to 304 KiB with no timing change. At wide DMA and a 192 KiB
early-projection quota, exact early subsets do not meet all
the original output deadlines in the tested menu. A free
half-width record on the unchanged exact port orders meets
them in 176 KiB. Paying one shared vector tick per row per
conversion misses the deadline. The comparison identifies a
capacity opportunity dependent on conversion placement and
accuracy through this output GEMM. The upstream FC2 arithmetic
test supplies no numerical authorization for that projection.

The [port-side converter and exact backing replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/d117812272ab75f5060081502d9c42381bfba0f3/reports/statistics/2026-12-20-sana-output-port-codec/README.md)
extends the static comparison at the same cap and deadlines.
A converter holding the result port for both conversion and
transfer needs 177 KiB and meets all five times at wide DMA.
Keeping five panels local and spilling the four remaining
FP32 panels in an alternating layout also meets all five
times at 176.5 KiB. The exact witness pays 2 MiB of backing
traffic. Two contiguous spill placements with the same byte
inventory miss the contract. The surviving case for the
converter depends on DMA service or traffic budget during
the feedback lifetime as well as receiver accuracy.

The [cross-attention query prefetch replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/90be3111c9864a1e851348fe64e682bc04a2e7f4/reports/statistics/2026-12-20-sana-cross-q-prefetch/README.md)
checks that opportunity against the next operator's weight
traffic. Both wide-DMA routes prefetch five K128 blocks into
the same disjoint argument slot at the same earliest and
latest feasible times, with every original completion
unchanged. A 160 KiB indivisible request needs 640 contiguous
ticks on both ports, while neither trace has more than 320
consecutive common idle ticks. The result supports exact
backing for this client with tiled prefetch, despite its
larger DMA inventory.

The [joint port window under retiming](https://github.com/Vokerlee/tensor-inference-experiments/blob/8d3b66a76d0cbb3bbd52bb5beeac281a050c9bf9/reports/statistics/2026-12-20-sana-joint-prefetch-window/README.md)
extends the preflight from one recorded timeline to all start times
at the verified resource orders. Intersections of earliest and latest
starts, checked against cross-port dependencies, agree with exhaustive
enumeration on 140 small graphs. The indivisible SANA request still
has no admissible joint gap at those orders. With free orders, the
best tested list controls miss three deadlines by 576 ticks and the
necessary bounds remain inconclusive. Keep tiled prefetch in the
compiler when it preserves these port orders. A general claim about
reordering would require a stronger feasibility result.

A [phase-controlled result-port replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/0c3e6933a7e36f4a4ced33fea2ab366acaa21035/reports/statistics/2026-12-20-result-port-arrival-phase/README.md)
keeps each native order and inserts the same background request at
different phases. A 256-tick request can change the best ConvNeXt
placement. With a reserved grant, the phase-aware reference saves
77 ticks in total over five controls, while exact packing matches its
worst completion. An early request-arrival bit has zero gain with
reservation. On SANA, reserving the background grant saves up to
5,811 ticks on the backed route. Placement still favors backing in
every tested phase. This separates the value of arbitration from
the value of knowing which representation to place before execution.

The [repeated-grant replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f0443b02650808278185bd95b05dc1f8cd1d8e72/reports/statistics/2026-12-20-result-port-burst-contract/README.md)
applies a single arbitration policy across a declared envelope of eight
nonpreemptive requests. At 10 B/tick, ConvNeXt retention tolerates a
129-tick isolated blockage at its tightest transfer. Eight requests of
34 ticks per 1,108-tick period are enough to reverse the worst sampled
completion, from a 130-tick unloaded lead to a 17-tick disadvantage.
At 16 B/tick, with 138-tick requests, it meets the first-gradient
deadline and beats packing by at least 545 ticks in every matched
phase. An allowance that charges all background work released before
each deadline certifies the two uncontended deadlines for that
profile under request priority. Retention in the independent wide-DMA
SANA cut fails its first QKV deadline even without background work.
The architectural condition is therefore a bound on competing
service during the actual output windows, coupled to the native
transfer width and the graph's first and final deadlines.


The [resumable-grant transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/e1244e99455b6069e14da94e4adbf66bca79eb68/reports/statistics/2026-12-20-gradient-bounded-grants/README.md)
compares all legal grant positions at fixed native resource
orders on both ConvNeXt GRN captures. At 16 B/tick, two equal
pieces preserve both gradient outputs when the request arrives
before the first retained-operand read. The best uninterrupted
placement adds 12 modeled ticks to both outputs. The two
variants use the same arena. The other 11 settings per capture
tie or favor the uninterrupted grant. This transfers the role
of an intervening native read to a different graph. The storage
benefit from the Wan intake does not carry over to this cut.

The [two-port replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c283dc5ed4d7621f967fd43cd1bf314e833c8b0f/reports/statistics/2026-12-20-dual-sram-grants/README.md)
adds recurring argument-port clients at matched service and deadlines.
With staggered 138-tick requests on ConvNeXt, fixed independent
reservations finish at 8,683 model ticks and beat exact packing by at
least 1,167 ticks at every sampled phase. A paired grant reduces the
union of background occupancy from 1,184 to 1,104 ticks, while its
worst completion rises to 9,119. Availability has to cover the
windows in which a dependent operation can issue. Aggregate joint
availability alone does not rank the fixed schedules. The exact
resident route still fails the early-output requirements on the
wide-DMA SANA control. The evidence supports the addressed bridge
with fixed grants in the tested ConvNeXt regime and leaves synchronized
reservation without a demonstrated benefit on these graphs.

The [matched service comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/979c0f8333399c017f2ae3bbbc0a2545754f2eb7/reports/statistics/2026-12-20-bridge-dma-tradeoff/README.md)
gives the same 16 B/tick increment to the existing backing DMA
instead of adding the bridge. With staggered clients on both SRAM
ports, the reselected ConvNeXt backing plan finishes at 7,473
instead of 8,683 worst-phase ticks and advances the first
gradient in every tested phase. This prices SRAM contention
and assumes the foreground gets the declared DMA service.
The corresponding SANA improvement is below 0.4%, and the
16 B/tick bridge fails its early output requirements. In two
SDXL shortcut maps the 2 MiB local budget crosses a spatial
GroupNorm fence. A relaxed zero-cost local move loses to wider
DMA in the sampled serial tile schedules. The phase service
floor leaves the global ordering question open. A bridge
proposal therefore needs a concrete reason why backing
service cannot be increased during the consumer's window.

The [shared DMA follow-up](https://github.com/Vokerlee/tensor-inference-experiments/blob/7d8e27ab8e7f7670dd6bbd0d201413d807f95476/reports/statistics/2026-12-20-bridge-dma-contention/README.md)
charges identical DMA packet bytes, release times and deadlines at
both link widths. At the original first-gradient contract the
wider-DMA plan still finishes earlier in every tested phase. With
4,096-byte competing packets and a common first-gradient limit of
5,774 ticks, the best backed plan changes to a suffix allocation.
It meets the first limit and finishes at a worst-phase 8,704 ticks,
against 8,683 for the bridge. At 3,072 bytes the same deadline leaves
wider DMA faster. The 21-tick reversal changes the ranking in the
finite menu and requires both constraints. The deadline was chosen
from the bridge witness. No external consumer or implementation cost
has been measured to establish a reason for buying the bridge.

The [result SRAM route certificate](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e27e96715e152b7fdc907850590132dc9efc115/reports/statistics/2026-12-20-result-sram-route-certificate/README.md)
uses an achievable upper bound and compulsory service lower
bounds to screen placement choices. In the ConvNeXt calibration
it certifies the raw result-SRAM choice at 128 and 256 B/tick.
On the separate SANA LayerNorm-to-QKV graph, local retention
beats the best backing witness by up to 30,279 ticks with
narrow DMA and reserves 2,095,360 B of 2 MiB. Backing is faster
in every wide-DMA profile and uses 333,312 B. The certificate
abstains in all six SANA profiles, even after charging
compulsory work inside precedence windows. In two wide-DMA
profiles the gap in the bound is 158 ticks. These comparisons
use exact data placement, priced serial moves and unchanged
FP32 returns. Verify the assumed direct address paths before
using the model to size an accelerator.

The [mandatory-work route replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2c1985107c02e696a14d1c99e4afa3828c8eabaa/reports/statistics/2026-12-20-result-sram-mandatory-work/README.md)
keeps the same feasible finishes and separates anchor sampling from
work forced before and after each reader. Complete release windows
certify DMA in two wide-DMA SANA profiles. On both ConvNeXt captures
they certify resident raw placement at 64 B/tick. Counting distinct
ancestor and successor work additionally certifies DMA raw at
16 B/tick. At 32 B/tick the resident placement is ruled out, but
DMA and packing still need direct comparison. The rule certifies
10 of 16 profiles against 4 for the archived baselines. Narrow-DMA
SANA remains far outside the reach of this single-resource screen.
The evidence supports a conservative compilation filter with a
scheduler fallback.

The [multi-reader deadline transfer](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d43e9a81276eb784757818f97c3d7fb7404a3b5/reports/statistics/2026-12-20-graph-port-deadlines/README.md)
checks port demand before dispatch and compares against a feasible
raw witness. On held-out ConvNeXt service rates it preserves the
faster packed candidate at 24 B/tick, rejects packing at 96 B/tick
and leaves 48 B/tick to the stronger mandatory-work bound. That
bound puts packing at or above 15,317 ticks versus 15,072 for
raw result SRAM. With separate SANA raw residual and first-tile
deadlines, the independent windows exclude none of the 12 tested
layouts. The realized schedules attain both deadlines and a faster
finish in six cases. These results establish a useful role for the
filter and a concrete limit to selection before accounting for
cross-port scheduling and queue ownership.


The [whole-line gradient replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/ad7ecb085f117aae668d9302f6005523ec3499d9/reports/statistics/2026-12-20-gradient-line-ownership/README.md)
transfers the SANA and Wan [granularity comparison](#representation-and-access)
to separate exact forward and late gradient readers. At fixed
512 B transactions, per-panel padding makes the packed route
too large for the 58,584 B activation arena. When both readers
use the same K-major order, a single stream carries the tail
across panel boundaries. Reusing the tail line for assembly
fits two ingress slots at 58,368 B and finishes in
10,977–11,009 ticks through the gradient on the tested inputs.
Separate assembly storage permits only one ingress slot and
loses to the raw backing control. The result requires a shared
reader order and a bounded live assembly. Other inputs can
require an overflow path.

The [argument handoff replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c9553248537252ea245636c712a04c5ac63f8679/reports/statistics/2026-12-20-gradient-argument-handoff/README.md)
moves exact retention to the moment the FC2 argument copy is
available and explicitly retains that argument through all its
readers. On both captures with wide result service and two
FC2 slots, the original source read finishes the cut in 8,282
model ticks when it waits for issue and 8,192 after capture.
Rerouting exact bytes through the occupied argument slot gives
8,120 ticks after issue and 7,712 after capture, including
the extra argument reads and writes and the relay slot. Early
release and port reassignment contribute jointly. At 32 B/tick
result service the best static packed or backing control ties
the early relay. The different forward completion times account
for the whole gain; the exact gradient continuation is unchanged.
The proposed route needs physical access to the staged argument.

The [explicit transport replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2aeb5f6cfcdb5a3a0b6ae5ca64a0dad7ef108722/reports/statistics/2026-12-20-gradient-spill-transport/README.md)
prices both directions, including shared global DMA, local
transfer, result-port access and bounded staging. At 256 B/tick
result service and 4 B/tick global DMA, the bidirectional path
at 16 B/tick takes 8,094 ticks even when its moves serialize
with result work. Exact packing takes 10,860. Routing both
directions through global memory takes 20,020, and making
just one direction direct gives no win over packing. At
32 B/tick result service, packing remains faster than the
best local path in the narrow-DMA profile. Thus the modeled
advantage requires bidirectional local addressing and enough
result service. The wide-port schedule can reuse the existing
result service without a second independently arbitrated port.

The [paired insertion audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/0b5819a8f916c2d951d4548aa686b9e0cbde6229/reports/statistics/2026-12-20-transfer-insertion-windows/README.md)
keeps the existing staging dependencies and transfers a single-move
longest-path check between ConvNeXt and SDXL. Retiming nearby tasks
hides both 32-tick transfers for the first ConvNeXt packet at the
8,094-tick boundary. At the same horizon, frozen timestamps leave
no qualifying gap. The exact local pair enumeration agrees with
both sequential choices on the archived pairs. In a separate
barrier-free graph, sequential moves leave the 40-tick schedule
unchanged and joint insertion takes 38 ticks. This bounds the
scope of the scheduling choice even when every move preserves
the operand and its storage contract.

The [checkpoint and restore comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/3cd5f07cdd4ff6e9cd253ab00d21898771c1858a/reports/statistics/2026-12-20-grn-checkpoint-recompute/README.md)
prices the actual FC1 shape and the following global normalization.
Keeping the normalized GRN statistic avoids a full-spatial reduction.
The fastest conditional 16-bit input replay still loses to the fixed
retention control in the dense weight-gradient schedule, 6,888
versus 6,499 modeled ticks at one tick per issue and 8,192 B/tick
for programming. The shared matrix must switch weights between
restoring input strips and consuming them. The 16-bit route requires
a matching original forward. This is a declared gradient fixture,
rather than a native training measurement.

## Panel hints

[Receiver and timing](results.md#public-hints) asks which projections
remain distinguishable under every still possible request. The
[finite experiment](https://github.com/Vokerlee/tensor-inference-experiments/blob/83f0682e0a248b134721bd1b628a77c15e5ff4ce/reports/statistics/2026-12-19-panel-hint-receiver/README.md)
keeps one matrix and compares all seven binary partitions of four panels.
Each panel produces a common component plus and minus a contrast.
A public bit can identify either component before the panel is fully known.

| Receiver | No hint | Identify common component | Identify contrast |
|---|---:|---:|---:|
| ReLU with late residual | 8,281 | 637 | 1,183 |
| Two-channel LayerNorm | 49 | 49 | 9 |

The entries count the minimum peak states for the specified discrete inputs,
with the hint visible from the start and full disclosure after six of eight
blocks. Each row has its own accuracy criterion. In the first row the larger
alphabet favors identifying the common component. In the second row, centering
removes it. Fixing the ReLU residual at zero reduces the unhinted count to 781.
Releasing the best hint after three blocks increases both state counts while
leaving both fixed field widths unchanged.

The independent backward enumeration checks the finite example. A direct
history audit covers two blocks. Public control delivery and transition
work are outside these state counts. The constructed inputs give no estimate
of the distribution of requests in a trained network.

## Activation routing

The [selector comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/7f0947ab076c56de57aa71b1d2af6efeb204a63e/reports/statistics/2026-12-19-activation-tie-routing/README.md)
uses the same matrix and centered receiver as the [public control](#panel-hints).
The controller now computes the choice from its input. After six blocks
the larger contrast wins. Equal contrasts can be resolved by a fixed
index or by the common component. Both rules need 19 peak states when
the stream ends there. One further independent block raises the counts
to 21 and 208 respectively. The rules can then give different answers.

For the same tie rule with eight blocks and selection after six,
a supplied comparison bit leaves five bits of persistent state at the
receiver. The producer needs four bits in isolation. Packing the two
state labels takes eight bits at peak, equal to the best joint controller.
The comparison covers storage only. It leaves allocation, timing and
the implementation of the comparison open.

The [grouping check](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/statistics/2026-12-19-routing-components/README.md)
enumerates two to four branches. Direct decoding agrees with the
[grouping criterion](results.md#activation-dependent-routing) in 4,104
finite cases. Restricting the offsets to one shared value invalidates
the necessity argument. These constructed examples provide no estimate
of tie frequency in a trained graph.

The [directed-margin result](results.md#directed-margins) explains a
limit of these comparisons. With zero ambiguity and independent updates,
the constructed joint encoding cannot save a growing number of bits.
Its saving needs an asymmetric range and enough tolerance. The two
finite audits above do not test that regime. A block driving an actual
branch select must also supply the index if the exact route is required.

## Numerical agreement and performance

[Error propagation](../notes/supporting/systematic-and-random-error-propagation.pdf)
and the [simulator manuscript](../publications/gemm-simulator-accuracy/README.md)
supply context for comparing implementations. The separate
[selective-reference experiment](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/2026-11-24-selective-reference.md)
reproduces audited outputs but slows software execution. The
[controller replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fce18e301d525ca8f1d4e6e0c40f247200aaf871/reports/2026-11-24-controller-replay.md)
holds recorded choices fixed to isolate arithmetic changes.
These reports do not reproduce the manuscript's measurements.
