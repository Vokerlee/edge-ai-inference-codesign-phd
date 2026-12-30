# Which spatial graphs justify independent matrix returns?

**Series.** [Family](../SERIES.md#family)

**Status.** A complete conditional comparison and a rejected
deployment argument, with a constructive ordinary control
for complete blocks. The proposed integer graph has a faster
schedule in one resource model. A published sparse editing
workload does not satisfy its sufficient mask test.

**Basis.** [Final codes](../../../notes/core/when-final-rounded-codes-force-the-entire-affine-map.pdf) ·
[Mask theorem](../../../notes/core/a-mask-test-before-selecting-a-spatial-return.pdf) ·
[Cold delivery](../../applications.md#cold-residual-finish) ·
[Dense widths](../../results.md#dense-filtering-widths)

**Limit.** Two partial sums are an interface capability.
Their implementation, the chip frequency and the distribution
of real requests are separate questions. No deployment speedup
has been measured.

## The claim to defend

The observable codes can force an affine map. Its window
geometry then constrains ordinary programs. Check arithmetic,
demand and delivery before requiring another return.

## One decision from graph to machine

1. **Fix the observable.** The branch adds a shifted copy of
   its own input, rounds to even and clips. Require identical
   output codes on the entire bounded domain. Check unit
   coefficients and available magnitude outside the skip.
   Three reachable ties and independent tangent samples
   identify each affine row. A half-unit bias or a one-code
   tolerance can break the identification. The ten filter
   banks are trained. This particular graph is constructed.
2. **Grant software a choice.** With full tap rank across
   outputs, recover the whole translated patch matrix by a
   right inverse. Allow the ordinary program to choose its
   activation forms for the actual weights and mix patches.
   It has two linear features per input channel and one
   common spatial direction per issue. For P distinct input
   sites and k origins with right and lower neighbors it needs
   at least ceil((P+k)/2) issues, even with other work free.
   Different output-specific routing is a wider class.
3. **Construct the alternative.** Split 256 product lanes
   into two reductions and do the first inverse within each
   pair. The [exact division law](../../results.md#two-returns-before-an-exact-division)
   first prices the missing state. A signed row bound then
   removes it on the two trained cohorts. Changing only to
   an odd modulus can tie this result. The useful capability
   is access to the partial sums. General precision pairing
   and Winograd pipelines have precedents in
   [Bit Fusion](../../../literature/papers/2018-sharma-bit-fusion.md)
   and [unified inputs](../../../literature/papers/2025-li-unified-input-winograd.md).
4. **Price the same computation.** Load transformed weights
   and bias, stream coded patches, enforce the two-context
   wavefront and read a single-port skip store ahead of the
   vector consumer. At T=16384 independent patches, the last
   code finishes at 136500 modeled ticks against a lower bound
   of 139264. One fewer skip slot corrupts a live value.
   A paired clock below 136500/139264 of the ordinary clock
   loses the guarantee. The result is a lower bound on
   tick separation within the model, not an expected speedup.
5. **Decide on the mask.** For T tiles let F be all costs
   above 8T, including any addressing, observation or stalls.
   Pass if P+k exceeds 16T+2F. If only J isolated tiles are
   known, reject the certificate when 2J ≤ T+2F, accept it
   when 9J > 8T+2F, and count the actual geometry otherwise.
   With a supplied mask use a grid or a sparse set of sites.
   Each tile touches a constant number of cells. Dynamic
   dispatch must account for building or obtaining that set.

## When the receiver allows one code of error

With one stationary replacement filter the proof can use
[rank instead of coefficient identity](../../results.md#tolerant-filter-rank).
Every [tested bank](../../applications.md#tolerance-at-the-residual-output)
still requires at least one full-rank input channel. Thus the
same projection and isolated cold comparison apply. This
changes the receiver and restricts the replacement class at
the same time. Neither equivalence of the two tests nor a
bound for all position-dependent programs follows.

## Two different objections

**Can ordinary dense filtering simply use a larger transform?**
The [trained point test](../../applications.md#dense-reblocking)
permits arbitrary rational grids at minimal rank with a common
integral input map. All ten banks lack the span needed for
strictly cheaper ordinary rectangles at that rank. For a 5×5
output at least seven planes require wider weights. A program
may deliberately use extra products to fill an ordinary dot.
This alternative survives the minimal-rank exclusion.

**Are sparse image edits already a deployment?**
[SIGE](../../../literature/papers/2022-li-sige.md) gathers
six-by-six inputs for stride-one three-by-three convolutions.
A full four-by-four output contains four neighboring tiles.
Every union of such complete blocks has J=0. The proposed
sufficient comparison fails even for isolated edits and
free preparation. The source also evaluates FP32. Keep the
workload as a counterexample to identifying low changed area
with the needed isolation. A negative test says nothing about
the actual speed of SIGE.

## Why one projection cannot settle the full block

Take a 4×4 output and a 3×3 filter, with the same full-tap
input channel and two activation features per ordinary issue.
The translated window matrix has 16 rows and nine columns.
The input space has dimension 36. If a projection erases k
independent spatial directions, the projected dimension r
satisfies both r ≤ 36 and r ≤ 9(16−k). A count based only on
these k erased issues and the surviving dimension therefore
cannot yield a lower bound greater than

    k + ceil(min(36, 9(16−k))/2) ≤ 30.

Replacing 36 and 16 by 36B and 16B gives a ceiling of 30B
for B blocks, below the original target of 32B. Extra erasures,
operand bounds or [simultaneous constraints](../../../notes/core/how-many-independent-returns-does-a-convolution-need.pdf)
can change this ceiling.

## A constructive answer for full blocks

The [ordinary program](../../results.md#ordinary-dense-blocks)
uses a common horizontal sum and four corrections on each of
four vertical terms. A periodic decomposition handles the
remaining directions in twelve issues. Each of the 32 results
is one sum with one fixed spatial direction. Extra work relative
to the 36-product minimum lets the compiler pack all 64 products
in exactly as many issues as four paired tiles.

At the [recorded ranges](../../applications.md#cold-residual-finish),
three development and all five transfer banks fit. On the other
two, a difference of two column sums can reach 128. Changing
their input range would change the comparison.

## Let both compilers exploit overlap

[The retiling proof](../../results.md#staged-line-programs)
changes the paired reference on the same eight ranges. The
first line transform leaves four small and three large
activation forms. Using seven horizontal products on each
small form and eight on each large one fits the byte operands.
Two odd-residue fields give 26 issues per block. An ordinary
staged program needs at least 30. The former 32-issue
program is a valid member of that competing class.

The staged bound requires distinct real or complex line results
even without an intermediate store. With free fusion the lower
bound drops to 23 for one block. Shared inputs can also weaken it.

[The corresponding schedule](../../applications.md#retiled-spatial-service)
fails on the previous final sink. With five front and five back
vector lanes, a wider sink and address recycling it beats the
independent staged bound by 1770 ticks on 12288 blocks.
This narrow margin makes clock parity and the intermediate
contract material assumptions. No comparison with an unrestricted
fused compiler follows.

## Removing the intermediate obligation

[The input variation test](../../results.md#input-variations-after-fusion)
recovers the independent 27N bound from the final affine response
when each issue reads one vertical observation group of dimension
at most four in a direct decomposition. This replaces one premise
with another. The restriction is testable on the actual activation
forms. If a compiler uses at most two of six basis coordinates per
issue, a tie with the cold schedule already needs at least 3319
mixed issues. These can be cheap when the routing is available.
The continuous-strip scalar bound does not resolve that case.

## Holding the 52 prepared readings fixed

Both programs may repeat and mix readings across independent blocks.
The [cold path](../../applications.md#retiled-spatial-service)
takes 330006 ticks for 12288 blocks. Compare one ordinary issue
per tick at the same clock, granting free storage and routing.

| Ordinary program | Necessary issues | Reason |
|---|---:|---|
| [Real, two slots per channel](../../results.md#equal-activation-panels) | 333824 | The 49N product bound alone misses 16N/3 slots forced by a common direction. |
| [Wrapped, same quota](../../results.md#wrapped-words-and-final-codes) | 333824 | Use the factor 257 of 65535 or keep 16 low binary bits. The tap minors pass on all ten banks. |
| [Real, pooled input port](../../results.md#shared-port-without-channel-quotas) | 331776 | Every channel passes the real rank test. A single active channel would allow a 16N control. |

The last two relaxations have separate proofs. Eight banks admit
the split byte inputs. The smallest certified margin here is 1770
ticks. No measured chip speed follows.

## What survives on one image?

The relevant quantity is the number of distinguishable uses of a
site. Physical storage and arithmetic can give different answers.

1. [Peak-relative reconstruction](../../results.md#when-accuracy-forces-a-loss-of-window-reuse)
   can force a map with different steps at every incident patch.
   [Integer probes](../../results.md#how-local-quantization-changes-spatial-reuse)
   recover the affine dimension lost by treating a shared site as one code.
2. [Final rounding](../../results.md#identifying-overlapping-patches-through-final-residual-codes)
   preserves this test on seven stored banks in the proposed graph.
   With the same 52 input forms the pooled ordinary lower bound and
   the word bound with quotas therefore hold on one continuous input.
3. [Two inward paths](../../results.md#choosing-the-matrix-cut-from-the-readers)
   implement the required matrix handoff. [Raw forwarding](../../applications.md#one-raster-through-the-last-scale)
   reuses physical sites before either scale is applied to the copy.
   The 26-issue rate survives. Completion including tags costs
   330033 ticks, leaving 1743 against the pooled issue lower bound.

The extra return is sufficient here. Its necessity under a compiler
that can change the input forms does not follow. A narrow deadline
margin also makes the clock and the converter material to adoption.

## Decision

Retain the isolated comparison and withdraw it for unions of
full blocks at the old price of 32. For 26, keep the staged
comparison on independent blocks and the fixed-panel comparison
above. Keep channel quotas for the word result. Free fusion
with new activation forms may escape both classes.

The deployment question now turns on demand for the representation
and on simultaneous constraints from other readers.
