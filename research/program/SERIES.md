# Grouped research findings

[Dissertation assessment](ASSESSMENT.md) · [Conceptual synthesis](SYNTHESIS.md)

Read a group conclusion before its evidence. These groups organize existing
results, not a queue of new tasks. Paused groups retain their value. A reopen
condition is necessary but does not itself give priority or authorize work.

## Information

**Status.** consolidated

**Conclusion.** [Final codes](history/V1.md#v1-071) can expose overlapping inputs.
[Recoding](history/V1.md#v1-070) can leave a width floor.
[Tiling](history/V1.md#v1-068) survives some [slices](history/V1.md#v1-069).
[Routing](history/V2.md#v2-217), [width](history/V1.md#v1-067)
and [broadcast](history/V2.md#v2-216) interact.
[Adaptive range](history/V1.md#v1-066)
can enlarge a prefix. [Joint returns](history/V4.md#v4-038)
can replace six sums by four. The [trained count](history/V3.md#v3-038)
leaves three independent sums open. [Joint range](history/V1.md#v1-065)
can fix the last bit. [Joint rounding](history/V1.md#v1-064)
can beat [sums](history/V1.md#v1-063). On trained weights both
[exact sums](history/V3.md#v3-037) and [independent widths](history/V3.md#v3-036)
can fail to reduce traffic.
[Score access](history/V3.md#v3-035) changes [repair](history/V1.md#v1-061).
[Triples](history/V1.md#v1-057) can defeat pairwise plans. The [routing law](../results.md#routing-and-retention)
prices binary queries.
[Early observations](../results.md#score-observations) cost work.
[Limited reads](history/V1.md#v1-032) can exceed source size.
[Earlier bounds](history/V1.md).

**Basis.** [Partial reads and joint error](../results.md#collective-error),
[successive cuts](../../notes/core/decision-memory-across-cuts.tex),
[matrix bounds](../results.md#matrix-memory),
[packet bound](history/V2.md#v2-006),
[late receiver](history/V2.md#v2-099) and
[causal reserve](history/V2.md#v2-158).

**Defense impact.** [Scale grouping](history/V3.md#v3-039) needs a fixed
reference. [Shared inputs](history/V1.md#v1-037) give
an exact price of early control. [Parity](history/V3.md#v3-013) filters fixed columns.
[LTX](history/V3.md#v3-014) needs no guard.
[TinyViT](history/V3.md#v3-032) uses two sums. The
[SDXL bound](history/V3.md#v3-017) survives
[limited replay](history/V1.md#v1-040).

**Limit.** The general state space may be impractical.
[Block rates](derivations/cooperative-return-comparison.md)
can fail exact service even with unlimited batching.

**Reopen when.** Observations, input support or reconstruction cost change.

## Representation

**Status.** consolidated

**Conclusion.** [Mixing](history/V2.md#v2-223) saves [work](history/V2.md#v2-222) under [signed tests](history/V4.md#v4-040). [Decoding](history/V1.md#v1-075) alone fails on [overlaps](history/V2.md#v2-224). [Error](history/V2.md#v2-221) limits [reuse](history/V2.md#v2-220).
[Readers](history/V2.md#v2-219), [weights](history/V2.md#v2-218) and [bytes](history/V1.md#v1-073) price [products](history/V1.md#v1-074).
[Peaks](history/V2.md#v2-215) can cost bits.
[Pairs](history/V2.md#v2-214), [details](history/V2.md#v2-213),
[centering](history/V2.md#v2-212) and [packets](history/V2.md#v2-211)
price joint observations. [Omissions](history/V2.md#v2-210) and
[attention](history/V3.md#v3-034) can reverse a local choice.
[Alignment](history/V2.md#v2-203), [paths](history/V2.md#v2-204),
[thresholds](history/V2.md#v2-205) and [fusion](history/V2.md#v2-206)
constrain joint recovery. Test [overflow](history/V2.md#v2-207),
[clipping](history/V2.md#v2-208) and [pairwise failures](history/V2.md#v2-209).
[Order](history/V2.md#v2-177), [joins](history/V3.md#v3-016),
[release](history/V2.md#v2-178) and [replay](history/V2.md#v2-179)
can change the decision.

**Basis.** [Precision fallback](../../notes/core/precision-fallback-on-graphs.tex),
[joint observation](history/V2.md#v2-135),
[mixed readers](history/V2.md#v2-142),
[BF16 frame evidence](history/V2.md#v2-146),
[continuation bits](history/V2.md#v2-149) and
[bounded drift](history/V2.md#v2-151).
See [reader constraints](derivations/reader-aware-representation.md) and
the [equal-payload control](derivations/affine-baseline-equivalence.md).

**Defense impact.** [SANA gates](history/V3.md#v3-010) preserve a fixed choice per block.
[Visibility](history/V4.md#v4-025), [selection](history/V5.md#v5-019)
and [FP4 access](history/V4.md#v4-026) price scale information.
[Four paths](history/V3.md#v3-018) test joint precision.
[A scale bit](history/V2.md#v2-187) can require earlier state.

**Limit.** Check lattices, support, order and bins. Include origins and metadata in matched payloads.

**Reopen when.** A proof needs these limits, or a cost survives the best
static control at a justified output tolerance.

## Service

**Status.** consolidated

**Conclusion.** [Dense](history/V5.md#v5-053) and [strip](history/V5.md#v5-052) [rasters](history/V5.md#v5-051) use [arms](history/V5.md#v5-050).
[Visits](history/V5.md#v5-049) price a [shift](history/V5.md#v5-048).
[Cuts](history/V5.md#v5-047) can cost rows. [Fields](history/V5.md#v5-046)
replace a table. [Strips](history/V5.md#v5-045) share units.
[Placement](history/V3.md#v3-012),
[overlap](history/V5.md#v5-012) and [orientation](history/V5.md#v5-044)
shape delivery. [Reuse](history/V5.md#v5-021)
can help. [Early A4](history/V5.md#v5-022) saves bytes
but [row splitting](history/V1.md#v1-041) may suffice.
[SANA](../results.md#recomputable-data) recovers signs.
[Replay](history/V5.md#v5-020) can favor older state.

**Basis.** [Late recoding](history/V2.md#v2-147),
[capacity](history/V2.md#v2-152),
[cut](history/V2.md#v2-153),
[windows](history/V2.md#v2-154),
[returns](history/V2.md#v2-155),
[mixed widths](history/V2.md#v2-157),
[policy](history/V2.md#v2-158) and [signal](history/V1.md#v1-036).

**Defense impact.** [Codes](history/V5.md#v5-015), [width](history/V4.md#v4-024) and [return](history/V5.md#v5-016) constrain
[layouts](history/V2.md#v2-181) and [queues](history/V5.md#v5-017).
[Slots](history/V2.md#v2-182) trade for flags. [Folding](history/V5.md#v5-018) changes service.
[Admission](history/V5.md#v5-009) uses masks and weights.
[Serial](history/V5.md#v5-010) ties.

[LTX](history/V3.md#v3-008) benefits from retention.
[One slot](history/V1.md#v1-033) prices panels.
[Store split](history/V4.md#v4-022) and [returns](history/V4.md#v4-023)
can substitute.
[Roles](history/V1.md#v1-034) depend on load cost.
[Two instants](history/V1.md#v1-035) price both transfer directions.
[Shared inputs](history/V2.md#v2-176) may double peak storage.
[Joint residency](history/V5.md#v5-011) prices replay.
[Lifetimes](history/V5.md#v5-013) can force switches.
[Reuse](history/V5.md#v5-040) saves a panel.
[Sources](history/V5.md#v5-043) set residency.

**Limit.** [Staging](history/V3.md#v3-009) and [suffix placement](history/V3.md#v3-011)
need timely ports and live sums elsewhere.

**Reopen when.** A measured limit survives compiler controls.

## Family

**Status.** consolidated

**Conclusion.** [Fusion](history/V1.md#v1-072) costs links, [masks](history/V4.md#v4-039) panels.
[Responses](history/V2.md#v2-162) link
[routes](history/V2.md#v2-189), [products](history/V4.md#v4-029),
[outputs](history/V2.md#v2-193) and [widths](history/V4.md#v4-031).
[Order](history/V3.md#v3-021) uses [readers](history/V3.md#v3-022),
[sums](history/V5.md#v5-027), [fusion](history/V2.md#v2-194)
and [timing](history/V1.md#v1-047).
[Time](derivations/early-matrix-work.md) trades
[repair](history/V2.md#v2-195) for [service](history/V5.md#v5-029).
[Filters](history/V2.md#v2-198) risk
[padding](history/V4.md#v4-033) or [caching](history/V3.md#v3-027).
[Time](history/V1.md#v1-050) and [scale](history/V5.md#v5-034) price rows. [Replay](history/V3.md#v3-028) challenges
[fusion](history/V2.md#v2-199). A [sum](history/V1.md#v1-052)
aids [mixing](history/V2.md#v2-200) yet loses on
[finite words](history/V3.md#v3-029).

[Isolation](derivations/spatial-decision.md) needs
[slack](history/V3.md#v3-031) for fixed filters.
[Dense tiles](history/V1.md#v1-054) can tie.
[Retiling](history/V1.md#v1-055) and
[equal panels](history/V1.md#v1-056) separate. [Pooling](history/V5.md#v5-041).
[Routes](history/V1.md#v1-059) change [width](history/V1.md#v1-058).
[Swin2SR](history/V3.md#v3-033) excludes pairs.
[Groups](history/V1.md#v1-060).

**Basis.** [Errors](history/V2.md#v2-171),
[service](history/V2.md#v2-184),
[replay](history/V2.md#v2-185),
[late scale](history/V4.md#v4-021),
[controls](history/V2.md),
[design](derivations/graph-to-precision-design.md),
[cost](derivations/price-of-generality.md),
[graphs](../../notes/supporting/graphs-preserving-resource-requirements.tex),
[scope](history/V2.md#v2-002),
[test](METHODS.md#certifying-choices-for-the-family) and
[order](METHODS.md#when-one-graph-can-represent-another-in-a-device-comparison).

**Defense impact.** [Masks](history/V5.md#v5-036) can fail.
[Tiles](history/V5.md#v5-037) tie. [Scores](history/V5.md#v5-038) may need links. [Groups](history/V5.md#v5-039) and [pairs](history/V5.md#v5-042) help.

**Limit.** Post hoc.

**Reopen when.** [Order](derivations/producer-order-decision.md) changes.
