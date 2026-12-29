# Evidence and submission checklist

## Main results

Use the numbered checks in the [review archive](README.md#review-archive).
Apply each comparison to its own inputs.

- Checks 6 and 7 verify the analytical examples. Check 22 bounds child
  ordering on the 66 compact graphs. The comparison uses a fixed order
  across each decoder. The best order can differ between graphs.
- Checks 13, 14 and 16 establish the schedule and delay results in rounds.
  Check 23 compares measured races with the ranking rule still available.
- Check 5 covers complete export with four workers, including the reduced
  triple search. Equal files are required within each matched comparison.
- Check 24 verifies the third and fourth sets of 250 images. For each
  file use the published RGB image as reference. Gains of 6.37%, −1.00%
  and −5.50% are relative changes in mean squared error. The second
  interval includes zero. Error against the FP32 output is a separate
  quantity. Keep file size, fitting set and test set with the result.

## Filter loss guarantees

[Moving cutoff and rounding error](parts/tolerance.tex) · [Data and reproduction](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/fc4e7e800be6d3fe64d8388ef2563b13e5d8b29f/reports/statistics/2026-12-28-pbqp-export/tolerance)

Check 27 bounds the work needed for a fraction of the available
layer gain at recorded checkpoints. Check 28 compares a direct
per-filter tolerance against exact search on identical frozen
inputs. The certified quantity includes the reference loss.
Times cover the graph stage only. Check 29 covers unknown channel
weights, fixed-cardinality subsets and the minimum number of filter
substitutions on frozen inputs.

## Reusing an existing layer

[Inputs and proof procedure](parts/workers.tex) · [Capture records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export/compact)

Check 30 follows each method through its own export. The 66 violations
of the one-percent filter limit refer to the pair-descent inputs in
that run. The 59 in check 28 belong to an earlier frozen comparison.
Check 32 fixes the inputs for each layer and finds the minimum set of
edits to a given assignment. The count falls from 327 at exactness to
54 at one percent. The independent integer audit covers all 64 channels
of the worked example. For the other layers check 32 uses saved costs.

Check 33 compares channel identities across three captures. The sets of
66, 54 and 65 edits have only 26 entries in common. Recheck a changed
input before reusing a list. A layer certificate does not cover later
layers after updating their inputs.

## Parallel search controls

Check 31 bounds the potential benefit of starting additional searches
only once a worker becomes idle. Its unit is an expansion round. Use
check 5 for elapsed export time.

[Scheduling costs](parts/service.tex) · [Periodic dispatch and search changes](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/races/schedules/service.md)

Check 17 verifies the fourteen batch sizes. Check 18 holds the visit
sequences fixed and varies which visits incur a charge. Read all
thresholds in expansion rounds. The native time measurements use
separate trials.

[Worst completion and individual proof times](parts/minimax.tex) · [Pooled comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/races/schedules/minimax.md)

Check 13 verifies both exact ratios at four, five and six workers without
an optimizer. Check 14 replays the second five-worker schedule. Check 16
excludes a 443rd preserved deadline using the Python standard library.
Of 578 unavoidable delays, 526 have fixed identities. Five additional
timetables show that each of the other 52 can be avoided individually.
The reference
is the static portfolio minimizing the worst ratio, distinct from the
portfolio minimizing the number of missed deadlines.

[Which first proofs finish later?](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/races/cutoffs#when-does-restarting-actually-delay-a-proof)

Check 12 holds all worker slots fixed. In the offline archive, open
`docs/pbqp-stopping.html` to compare progress on each graph. Keeping
order 3 gives the largest individual saving. Keeping order 14 saves
more in total. The single extra state can cover both gaps.

[Sharp slowdown factors for five, six and seven workers](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/latent/protected) · [Proof and construction](parts/protection.tex)

Check 10 reconstructs two schedules for all 195,680 rounds without
an optimizer. The reported factors compare round counts to the same
static five-worker race. They give no speedup in elapsed time.

This is a release checklist. A test requirement remains open until its
artifact is linked. A method description alone cannot close a measurement.
Identifiers allow the authors to reconcile the earlier reviews without
publishing correspondence.

## Claims and controls

[Calibration transfer](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/latent/README.md) · [Protected race](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/latent/protection.md) · [Proof and controls](parts/protection.tex)

- Keep the 2,112 generated-calibration graphs separate from the 4,224 photo graphs.
- Checks 8 and 9 in the offline archive distinguish the frozen controls from the retrospective designs.
- State the seven-worker minimum only with the indicated static protection. Keep the two eight-way references distinct.
- Check 1 separates restart storage from the persistent-state result. Check 11 attains eight rules, six live states and five workers together with restarts. The 1,741 repeats are a minimum on the full timetable under all three resource limits.
- [Table rounding](parts/certificate.tex) concerns computed entries with equal lookups identified.

[Identical spectra](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/scripts/pbqp_cube.py) · [Counterexample and decoder control](parts/contrast.tex). Exact arithmetic through five vertices. The nine-vertex count follows from the proof. Report both the theoretical separation and the native losses on the compact sample.

[Joint order, storage and worker bounds](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/races/cutoffs) use one dedicated volume worker.
The unrestricted optimum with that worker may require migration.
The pinned alternative attains the worker bound, with more state slots.
Count one persistent state per live order. The proof excludes restarts.

[Capacity and fallback proofs](parts/portfolios.tex) · [Replay and independent lower bounds](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-geometry/races/fallback)

The unknown-count lower bound is for arbitrary serial work vectors.
The recorded twofold target is relative to the best library order.
Do not treat either bound as an elapsed speed ratio.

| Gate | Required evidence | Current scope |
|---|---|---|
| R1 science, R3.1–3 | Specify dependence and work sharing | [Order generation and channel tasks](parts/export.tex). |
| R1 CPU suggestion, R3.2 and R3.4 | Separate algorithmic and worker-count gains | [Time with fixed order on one and four workers](parts/portfolios.tex). The [file comparison](parts/export.tex) holds worker count fixed and checks matching bytes between exact solvers. |
| R1 sample, R3.3–4 | Disclose the sampling frame and failures | [Enumeration](parts/verification.tex) covers all 177 strict misses in 4,224 channel occurrences. The earlier 264 rows (226 distinct tables and nine misses) form a separate study. |
| R2.1–3, R2.5 | Distinguish formulating, solving and running. Define objective, minimizer, domains and option indices. Remove unused vertices | [Objective](parts/objective.tex). |
| R2.4, R2.6–8, R2.12 | One referenced numerical example with vector and matrix costs. Explicit removal of isolated vertices, message direction and conditional recovery | [Example](parts/objective.tex) and [reduction rules](parts/method.tex). The [R1 and R2 panels](figures/reductions.tex) use the [same numerical instance](figures/choice.tex), show the cost additions and preserve the conditional recovery choices. |
| R1 loops, R2.10, R2.13 | Separate deterministic R0/R1/R2 and heuristic RN. Explain why R1 appears twice and show the actual stop test | [Pass sequence](parts/method.tex). R2 absent from the prototype. Do not equate terminal RN with exhaustive enumeration. |
| R2.11, R2.14 | Explain memory indirection, degree scan, inactive vertices and small-graph costs | [Source audit](parts/prototype.tex). Timing and active-only min/max variants remain outside the CPU paper. |
| R2.16, R3.4 | Record CPU, GPU, OS, compiler, host threads, blocks, launch sizes, device limits, clocks, candidate caps, synchronization and seeds | [Xeon and EPYC, both decoders on each host](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-export/crossover). All 16 pairs favored residual search. CPU and run order vary together. File equality holds within each cell. No cross-host bitwise guarantee or GPU performance claim. |
| R2.18, R3.3–4 | Keep paired speedups and image loss separate | [Per-image wins, losses and net effect](parts/verification.tex). |
| R2 presentation 3, R3.2 | Identify the limits of a device comparison | [Prototype](parts/prototype.tex) documents the reduction policy. No CUDA speed or transfer claim. |
| R2 presentation 2 and 4, R3.2–4 | Link the exact subdirectory and source revisions. Compare with current search and compiler methods | [Sources](parts/references.tex) and [replay index](README.md). Provide a machine-readable assignment per new run. |

## Figures and source integrity

- R1 presentation and R2.9, R2.15, R2.17, R3.4–6. Inspect both
  [the paper](article.tex) and [the supporting document](evidence.tex)
  in the compiled proofs. Source of each schematic is the corresponding
  local TikZ file. Historical CPU/GPU illustrations and arbitrarily
  labelled function-index axes are excluded. Retain the timing table,
  reference to each numbered float and legend for every plotted quantity.
- [Open the order coverage example](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/docs/pbqp-portfolio.html)
  and compare the seven disjoint lists with the main text. The
  [browser check](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/scripts/pbqp_portfolio_check.py)
  rebuilds every entry from graph counts. No web service is needed
  to use either demonstration.

## Filter code experiment

The [representation and conditional minimum](parts/quartet.tex)
give the permitted values, coupling, tie rule and boundary of the
optimality guarantee. The [matched search](parts/weight-results.tex) must return the same
integer vectors on all 608,256 decisions. [Timing records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-tree)
separate native search and process costs. Match the file hashes to the
[feedback study](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-feedback) before transferring quality results.
The [complete files](parts/runtime.tex) use one scale per row after
exact expansion. The two-slot control wins on TAESD3 source error.
The [older controls](parts/controls.tex) retain the wider reference. [Per-image outcomes, summed gains and losses and all layer
checks](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/fa7ec477a43aa1c04f843a15774b0867518ffb93/reports/statistics/2026-12-27-pbqp-quartet)
include the wider competitor that wins on both models.

[Coupled and independent decisions](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/4e0330d44c76a50c6866e7cb092f3819260a1afc/reports/statistics/2026-12-27-pbqp-coupling)
test the dependency claim separately from code choice. The
[30-layer deployment check](parts/controls.tex) and [host records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/4e0330d44c76a50c6866e7cb092f3819260a1afc/reports/statistics/2026-12-27-pbqp-runtime)
keep packed, cached, emulated and oneDNN claims separate. One pilot
was rejected on accuracy. The oneDNN control wins on fidelity and
time with higher nominal filter storage. Include the shared lookup
table when comparing implementation storage.

The [complete files](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/b39869ea84a73db225c54a1e506856217b4fb94b/reports/statistics/2026-12-27-pbqp-packet) add three interior
convolutions and store the two boundary filters in binary16. Use
[independent-step 35-layer results](parts/expansion.tex) for a storage decision. Keep source
MSE separate from FP32 deviation.

The [residual path](figures/residual.tex) gives the sign of the shortcut
correction. Check two independent questions before attributing the gain
to the search. Does the [gain survive bias correction](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/8a625f44fe8f1a9ed69278b4fbda3f1d2eb11114/reports/statistics/2026-12-27-pbqp-target)?
Does the [same file transfer to larger images](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/8a625f44fe8f1a9ed69278b4fbda3f1d2eb11114/reports/statistics/2026-12-27-pbqp-native-size)?
The companion includes the TAEF1 loss on mean error despite 22 wins
in the centered calibration comparison.

## Reading the evidence as a reviewer

| Question | Where to check it | Boundary |
|---|---|---|
| What exactly is minimized, and what is returned? | [Finite assignment and cost](parts/objective.tex), [costed graph](figures/choice.tex), [conditional recovery](figures/reductions.tex) | A two-vertex example uses arbitrary units. All dataset results are separate. |
| What is the parallel contribution? | [Thread ownership](figures/workers.tex), [conditional update](parts/quartet.tex), [matched timings](parts/weight-results.tex) and [rounds](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/9a9a820ba3d8fe9c53acc65a21d899d226ea9ac5/reports/statistics/2026-12-27-pbqp-prefix) | Identical labels and update counts are required within a timing comparison. The four-thread algorithm ratio and the one-to-four scaling ratio share a denominator. |
| Are the filters real, and is the output checked? | [Code layout](figures/quartet.tex), [test records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/fa7ec477a43aa1c04f843a15774b0867518ffb93/reports/statistics/2026-12-27-pbqp-quartet) | All 30 residual convolutions in each named checkpoint. Two models on the same images do not constitute two independent datasets. |
| Why can exact search lose on images? | [Held-out controls](parts/verification.tex) | Graph costs condition on fixed inputs. |
| Was CUDA faster? | [Prototype source](parts/prototype.tex) | No GPU timing claim. |

## Generated inputs and matched export

Check [all eleven compressed files](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/97dd1a21eb3de16ea0d27edfd8ac80d4ba35d18a/reports/statistics/2026-12-27-pbqp-generated), not just the three group-feedback rows.
Use the published RGB image as reference for 41.2% and 14.8%.
The three comparisons use equal bytes, the same feedback and the
same integer kernel. Eight pilot items select the input convention.
The 64 scored items are separate and have no role in fitting.
Their timing excludes generation. Report the FP32 quality gap,
the largest refinement error and the calibration hash difference.
A cross-CPU export can yield different files.

Keep the [wider alphabet control](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-alphabet)
on the first 64 inputs separate from the [switch comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-taps)
on the next 96. Check the 50.75%, 26.19%, 5.92% and 2.42% reductions
against dense, two-slot, magnitude and independent controls respectively.
The 1.10% reduction against one choice per channel is inconclusive.
All refer to the ratio of mean errors against the published image.
Use the [batched control](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-batching)
for the 1.09 and 1.45 export ratios. They refer to a fixed mixed codebook
and include writing the file. They do not measure switch optimization.

## Earlier codebook comparisons

[The complete second shard](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/401bdd9acec7a424fcf69ec8c5c1d321bb79c7e6/reports/statistics/2026-12-27-pbqp-confirmation) has
250 new records. Check all three overlap keys. The primary metric
compares with the published image, not with FP32. Keep the 53.52%
and 26.32% descriptive gains against fixed formats distinct from
the 2.77% gain against independent switches. The latter has a
99% paired interval of 0.47–5.53%. Report the unresolved comparison
with choosing one codebook per channel, both near ties against
upgrade controls, and the higher accuracy of larger per-tap INT4.
Do not present the smaller file as a working-memory bound.

## Combining proposals

- [Check the reported quantities](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/scripts/pbqp_check_results.py) against the archived inputs, search records and RGB errors. The [image-level audit](parts/verification.tex) separates total savings, losses and the range after omitting each image. These ranges are distinct from statistical intervals. The [verification run](https://github.com/Vokerlee/inference-tensor-graph-experiments/actions/runs/52167727669) recomputes figures directly. Round seconds only once from the original observations.

- [Fifth-shard decision](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-prospective) uses eight selection inputs followed by 120 test inputs. Check both choices, the six pairs of errors in the [ranking diagram](figures/selection.tex), the split hashes and all five contrasts. The zero contrasts use the same file. The 5.55% difference concerns calibration with the search held fixed.

- [Reduced split control](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-reductions) checks all 18 fits per decoder. Compare the reduction with the variable-domain split loop on its own host. The current abstract compares exact export with the reduced triple search. The fixed-loop ratios describe earlier controls.
- [Backend intervention](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-backend) holds the encoded inputs fixed. The [matched-input replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-choice) also compares the earlier fourth-shard files on the same 125 inputs. These are diagnostic samples. Selection windows overlap and supply no new test inputs.

- [Independent enumeration](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-census) certifies all 264 archived scores. Deduplicate costs before counting 226 different tables. Recompute the [witnesses](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-distance) for the two proposal examples from tables 47b8a624 and 2dd71081. Do not equate distances from an incumbent with unavoidable steps for all solvers.
- [Pairwise search](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-challengers) reuses the third shard. The [fourth shard](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-domain) changes the files and data and reverses the relative error. Keep both signs together in the main results. For the earlier codebook result retain both baselines and the refitting count. Use the adjusted intervals for the four planned comparisons.
- [Traversal scheduling](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-parallel) uses distinct hosts from the solver timing experiment. Compare concurrent and serial factor construction within the same library. Never multiply timing ratios from separate experiments.

- [Third-shard test](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-third). Preserve all four planned contrasts and the 98.75% paired intervals. The 215 wins and 6.37% reduction concern published-image MSE for a fixed TAEF1 fit. The 218 strict cost gains are rows of the local objective under descent inputs.
- [Complete fitting](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-repeated). Compare matched bytes within each machine. The five timed rounds compare exact search with projection and split triples. Keep the faster descent files separate. Do not equate the EPYC file with the Xeon quality test.
- [Coarse guide](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-guides). Recheck strict losses against the original integer tables. Ten changes at full precision were all ties. At reduced precision 25 of 66 were strictly worse without the correction.
- [Reader](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-reader). A native process without the training checkpoint reproduced all eight reference outputs for one fixture. The floating-point path uses different activation arithmetic.

- [Location and scheduling](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-order) distinguishes cyclic order from a fixed spatial effect. [Allocation checks](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-components) certify 66 small capacity problems, not the nine-choice problems.
- Check every term in the [integer bound](parts/guide.tex) and [implementation](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-squares). A guide alone never certifies the original integer minimum. Tie handling must retain the initial incumbent or the first strictly better optimum.
- Treat the [198-row comparison](parts/order-controls.tex) as saved-table throughput. All six CP-SAT checks timed out with feasible solutions. For layer-at-a-time timing include the guide. Never infer whole-export speed from the two solver timers.
- [Image errors](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-rotations) compare each method on its own forward trajectory. The TAEF1 calibration digest can change across hosts. Keep the negative TAESD3 result visible.

## Publication checks

- R1 missing table, R2.15, R3.4–6. Build in a clean checkout. Fail on
  missing references, undefined citations, missing characters, overflow
  or unresolved question marks. Check the actual submission PDF in a
  second viewer, including every figure, table and cross-reference.
- R2.9 and presentation 1. Use original vector figures with text labels
  and stated quantities. Identify the source, license and adaptation
  for any external visual. No generic CPU/GPU illustration.
- R2.17. Label axes, units, ordering, selection of ticks and sample sizes.
  Use log scale for wide positive ranges and a signed scale or separate
  gain and loss panels across zero. Publish the full table behind any plot.
- R3.5–6. Read equations, figures, captions, method and conclusion in
  order. Define every quantity before use, check the English and verify
  that the abstract and conclusion distinguish measured effects from
  proposals. Preserve all counterexamples and scope restrictions.
- Confirm author consent, contribution attribution, rights, affiliations,
  conference track, format, page limit and PDF metadata before submission.

## Residual representations and exact export

- [Representation separation](parts/separation.tex) uses an exact
  undamped triangular factor and both zero and strict local incumbents. Its exponential
  comparison concerns the settled-square bound for a prescribed order.
- [Pilot](parts/volume.tex) and [full export](parts/export.tex) use
  distinct inputs to the score. The pilot ranks rounded saved vectors.
  Full fits order the metric before factorization. Timings include
  all rows. Count transfer only on the 2,079 other channels per model.
- [Full archive](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-export)
  includes timings for exact solvers, independent ToulBar2 checks,
  graph hashes, prefix counts and the complete audit procedure. The two
  host experiments have different controls. Never combine ratios across
  them. The first five-second pilot had 11 timeouts. The later one-core comparison allowed all three solvers to finish on every graph.

- [Rounding audit](parts/corrections.tex) covers the conversion to integer
  prices under the stated uncertainty set. The shared-code result is
  conditional on equal lookup values before rounding. Check all 33 × 64
  decisions in each audit separately from the timing comparisons.
- [Exact arithmetic check](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/5d95cc89c9cd917ff5e050ac79827a5e593980f1/scripts/pbqp_separation.py)
  verifies every position from both initial incumbents at sizes 7 through 12. Check [static order races](parts/portfolios.tex) separately from throughput on decoder graphs. Count expanded
  proper prefixes. This compares residual representations under a fixed
  rule, not the general complexity of solving the discrete tables.
- [Reconstruction](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/f30e7f1bd7b2bcee68f0823d2787a71d4e381857/reports/statistics/2026-12-28-pbqp-geometry/compact) compares search work on matched development
  graphs. The missing entries change preparation data. Neither packet
  size nor prefix counts are measures of inference latency.
- [Confirmation](figures/confirm.tex) compares algorithms on the same
  worker budget over 12 paired rounds per model. The two calibration
  sets have disjoint image hashes. Distinguish graph and export ratios
  from scaling with worker count and from latency during inference.

- [Single-core replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/f30e7f1bd7b2bcee68f0823d2787a71d4e381857/scripts/pbqp_check_single.py) reprices 594 assignments. Count the two losses to reduced triples as well as the 64 wins. Distinguish the three-round replay from the earlier five-second checks.
- [Reconstructed transfer](parts/gram-blocks.tex) counts all channels on changed inputs, including the development positions. The consumer sees 324 additional entries per graph. Do not equate this with a smaller deployed model or cheaper transmission without measurement.

- [Order races](parts/portfolios.tex) charge the minimum expansion count in the ideal calculation. The native driver charges all setup and work until cancellation. Keep the 33-graph timings separate from the 2,112-graph order-transfer counts.

- [Exactness premium](parts/images.tex) uses paired timing on different
  fitted files. The 77 and 83 misses condition on pair trajectories,
  the 91 and 94 on exact trajectories. They are separate from the
  88 and 89 radius counts on another fit. The median gains refer only
  to strict misses. Consult the [complete records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/5d95cc89c9cd917ff5e050ac79827a5e593980f1/reports/statistics/2026-12-28-pbqp-export/premium)
  before discussing the relative importance of fitting and final quality.

- [Per-graph coverage](parts/portfolios.tex) uses one denominator per
  graph across both policy classes. Check every portfolio and its lower
  witnesses against the exact count matrices. The twofold threshold
  is illustrative. Include factors one and four and the cross-decoder
  transfer failures. The 5 and 8 slots include volume.
