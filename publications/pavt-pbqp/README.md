# Parallel PBQP Search with Squared Residuals

**Roman Glaz, Ivan Shumakov** · Working manuscript. Preserve this
order in the conference form, title page, running head and metadata.
Both authors are affiliated with Moscow Institute of Physics and Technology,
Dolgoprudny, Russia.

[**Reproduce the paper**](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/pbqp-paper.md) · [Abstract](submission-en.txt)

The [English submission abstract](submission-en.txt) and [manuscript](article.tex) lead with
the search bound, parallel schedules and file preparation measurements. The
[companion](evidence.tex) documents graph reductions and the decoder controls.

## Start here

| Result | Interpretation | Verification |
| --- | --- | --- |
| [Same cost tables, different proof work](#search-order) | A bound that retains residual information can distinguish orders that the discrete tables cannot. | Mathematical family, arithmetic checks, 66 compact graphs |
| [Parallel search](#parallel-schedules) | With five workers the optimal worst ratio falls from 2.486 to 1.999 with pauses and to 1.975 with migration. At least 578 individual completions move later relative to the selected static optimum. | Expansion rounds on 4,224 inputs |
| [Batch execution](#cpu-execution) | Extra orders reduce ideal rounds while increasing measured time. The 5.64× and 4.64× gains concern export versus reduced triple search. | Matched timing trials, complete files and cross-host controls |
| [Reusing a fitted layer](#apply-the-method-to-a-new-filter) | At fixed inputs, 327 filters required a change for exactness and 54 for the one-percent bound. Recompute the decision when inputs change. | [Audit of the edit sets](checks.md#reusing-an-existing-layer), checks 32 and 33 |
| [Exactness and application](#verification-and-local-search) | A proof is about a rounded graph at fixed inputs. Lower reconstruction cost need not improve final images. | Local search, beam updates, verification quotas and search limits |

## Scope

The contribution concerns parallel graph search with a residual representation.
The decoder is an application. Exactness holds for a rounded graph at fixed inputs.
Performance figures refer to CPU work, including the surrounding file preparation.
The [source audit](parts/prototype.tex) explains the limits of the CUDA comparison.
See the [verification](parts/verification.tex) and [release checklist](checks.md).

## Apply the method to a new filter

**Begin with one filter at a fixed input.** Use this formulation when a
change at one position adds a known vector to a common residual. Compute
that vector before any nonlinearity. Keep the candidate vectors, original
reference loss and within-position inner products. Do not mix arrays
from different upstream fits.

**Check a real layer first.** From the extracted verification directory,
use Python 3.12 with NumPy 2.5.4. No model or compiler is required.

    d=reports/statistics/2026-12-28-pbqp-export/compact/taef1
    python -B scripts/pbqp_retain.py "$d/layer.npz" --reciprocal 100 --check "$d/answer.json"

At a one-percent allowance the saved solution keeps 58 of 64 filters.
Only channels 2, 12, 14, 19, 20 and 33 (zero-based) must change. Replace
the input graphs if the upstream fit changes and repeat the check.

1. Open the [worked example](parts/workers.tex). Its [array guide](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/pbqp-fitting.md)
   shows how to turn input patches, a target and nine candidate filters
   into a PBQP instance. It also recovers the selected coefficients.
2. In the extracted verification kit run `python -B scripts/pbqp_integer_check.py`
   to verify 66 real optima with Python 3.12 and NumPy 2.5.4. No compiler is
   needed for this step. With GCC 13 and OpenMP run
   `python -B scripts/pbqp_fit.py` for the worked example.
3. For a complete layer, use `python -B scripts/pbqp_layer_test.py` in
   a fresh extraction. For a layer that is already fitted, follow
   [Keep admissible filters](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/pbqp-fitting.md#keep-admissible-filters).
   Checks 32 and 33 show what changes when the input graphs are rebuilt.
4. For a batch, assign separate filters to workers first. If considering
   spare workers at the end of a queue, estimate the remaining opportunity
   from the [per-layer comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/schedules#backup-searches-at-the-end-of-a-queue).
   For a deadline on a single filter, use the [parallel schedule analysis](parts/portfolios.tex).
5. Choose the [stopping rule](parts/tolerance.tex) before comparing
   timings. The complete export comparison with reduced triples requires
   exact graph minima on both sides. Pair descent typically costs less
   but supplies no certificate. Check 30 compares each method with its
   own upstream fit. Check 31 bounds savings in expansion rounds only.

The supplement is a reference. The worker interface, stopping rule and
image comparison suffice to reproduce the application without reading
the material on minimax scheduling.

## Reading order

1. [Graph and application](parts/recombination.tex) fixes the choices, costs and numerical contract.
2. [Corrected bound](parts/guide.tex) and [separation](parts/separation.tex) explain which information is missing from the tables.
3. [Vertex order](parts/volume.tex) and [matched experiments](parts/export.tex) separate ordering, scheduling and solver effects.
4. [Image outcomes](parts/images.tex) delimit the meaning of an exact answer.

## Review archive

[Build the author review archive](../../.github/workflows/review-packets.yml) · [Run workflow](https://github.com/Vokerlee/edge-ai-inference-codesign-phd/actions/workflows/review-packets.yml)

Select the manuscript revision in GitHub Actions. The workflow reads
the experimental commit from the bibliography, replays its checks and
rebuilds the paper and supplement from isolated source archives.
Download `pavt-pbqp-review` and extract the inner ZIP. This copy includes
interactive examples and verification records for author review. Send
only the files required by the chosen venue.

**Quick check.** From the directory containing `comparison.csv`, run
`python reproduce_table.py` with Python 3.12. This reads the bundled
measurements without installing dependencies or running a model.
Use `python reproduce_table.py --pairs > pairs.csv` for the individual
observations. The two opening pages of the supplement map each main
result to its evidence and numbered check.

Read the [four-row rounding example](parts/rounding-example.tex) to
see which cost is certified. For the timing comparison, keep the same
baseline and timed interval within each row. The largest ratios concern
search alone. The export rows include proposal generation and file output.

Run `python reproduce_table.py --schedules` to recreate `schedules.csv`.
The two `verification/*-native.json` files contain 15 paired trials per
decoder. Faster counts trials with lower total time than four workers
using volume. Use these records for the batch figure. The complete export
timings in `comparison.csv` come from separate runs.

**Full check.** Extract `verification/pbqp-verification.zip` separately.
In the extracted directory, run `python verify.py --list` to select a
check or `python verify.py` to verify every stored result in the kit.
The interactive HTML examples are under `demos/` in the outer directory.

[Explore order coverage for every graph](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/pbqp-portfolio.html) · [Interactive filter graph](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/pbqp-witness.html) · [Cost of exact fitting](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export/premium)

Download a standalone HTML file and open it locally. In the first,
remove a fixed order and inspect the uncovered channels. In the second,
try removing one
position from the nine-site move, then vary the order information and
worker count on the separate mathematical example.

## Search order

[Check the order-separation proof without model downloads](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/scripts/pbqp_separation.py).
Run `python3 -B scripts/pbqp_separation.py` from the linked experiment
revision. It uses only the standard library. The [parallel search bound](parts/portfolios.tex)
counts expansion rounds in races of independent fixed orders. Do not equate
these counts with execution time or the speedup of the decoder exporter.

[Perfect child ordering](parts/children.tex) · [Mandatory work and replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/children/README.md)

Check 22 compares the ordinary traversal with its minimum expansion
count for a fixed order of vertices. The optional native replay tests
attainment on 2,178 graph and order pairs. The comparator can see an
optimal assignment. Its counts provide a bound on search work.

[Why volume can fail](parts/contrast.tex) · [Exact and native checks](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/contrast) · [Illustration](figures/contrast.tex)

Even matching every local eigenvalue leaves the direction of the
linear term undetermined relative to the alternatives. On a
constructed family, resolving that direction reduces the worst order
from 48,427,561 to nine expansions at nine vertices. On the compact
decoder sample this ordering loses on 63 of 66 graphs.

## Parallel schedules

[Proof and measured costs](parts/ownership.tex) · [Worker assignments and replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/schedules/ownership)

Checks 25 and 26 replay the schedules and paired CPU records.
The independent C++ enumeration excludes better assignments for
four and five workers. The six-worker bounds remain distinct.

[How many search orders protect every graph?](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/coverage) · [Proof and transfer](parts/portfolios.tex)

The minimum includes the order computed from the current residual.
The comparison uses expansion counts relative to each graph's best
fixed order in a 32-order library. Wall times are a separate test.

[One schedule, three matching bounds](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/cutoffs) · [First 216 rounds](figures/resident.tex) · [Proof](parts/portfolios.tex)

Without restarts the joint minimum is eight rules, seven live states
and five workers, including the dedicated volume search. Without
pauses seven workers are necessary. Restarting reduces peak storage
to six states with enough workers. The bounds apply to expansion deadlines on all 4,224 archived
graphs. The [offline checker](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/scripts/review_archives.py)
packages the raw counts and replays the lower bounds and joint schedule.

[Why four workers fail on TAEF1](parts/portfolios.tex) · [Verify the five-worker schedule](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/schedules)

The schedule and lower bounds assume one expansion per round and free
switching. The four-worker batch timings below use actual elapsed time.

[Worst completion and individual proof times](parts/minimax.tex) · [Pooled comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/schedules/minimax.md)

Check 13 verifies both exact ratios at four, five and six workers without
an optimizer. Check 14 replays the second five-worker schedule. Check 16
excludes a 443rd preserved deadline using the Python standard library.
Of 578 unavoidable delays, 526 have fixed identities. Five additional
timetables show that each of the other 52 can be avoided individually.
The reference
is the static portfolio minimizing the worst ratio, distinct from the
portfolio minimizing the number of missed deadlines.

[Saving one state](parts/portfolios.tex) · [Timetable and four obstructions](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/cutoffs#meeting-all-three-minima-with-restarts)

Check 11 proves that eight rules and five workers can use six live
states with exactly 1,741 repeated expansions on the full timetable.
This cost applies before stopping at a particular graph's first proof.

[Which first proofs finish later?](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/cutoffs#when-does-restarting-actually-delay-a-proof)

Check 12 holds all worker slots fixed. In the offline archive, open
`docs/pbqp-stopping.html` to compare progress on each graph. Keeping
order 3 gives the largest individual saving. Keeping order 14 saves
more in total. The single extra state can cover both gaps.

[Scheduling costs](parts/service.tex) · [Periodic dispatch and search changes](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/schedules/service.md)

Check 17 verifies the fourteen batch sizes. Check 18 holds the visit
sequences fixed and varies which visits incur a charge. Read all
thresholds in expansion rounds. The native time measurements use
separate trials.

### Transfer and protection

[Protect a static race after recalibration](parts/protection.tex) · [Test on 2,112 new decoder graphs](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/latent/README.md) · [Two short schedules](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/latent/protection.md)

Five workers meet all 4,224 original deadlines but lose to a static
control on the new calibration by 32 misses to nine. Preserving that
control on arbitrary counts while meeting all original deadlines
requires exactly seven workers. The alternative schedules were
designed after the transfer comparison.

[Recorded deadlines and unseen inputs](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/fallback) · [Proof](parts/portfolios.tex)

With eight workers the smallest whole-number fallback factor is four
without fitted deadlines and eight with them. A larger factor allows
more work on an adversarial input. These factors describe worst-case
search rounds relative to the best fixed order on that input.

[Sharp slowdown factors for five, six and seven workers](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/latent/protected) · [Proof and construction](parts/protection.tex)

Check 10 reconstructs two schedules for all 195,680 rounds without
an optimizer. The reported factors compare round counts to the same
static five-worker race. They give no speedup in elapsed time.

## CPU execution

[Which tasks should run concurrently?](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/948e0b750fd7e780ff80b4005eab6d974cb60231/reports/statistics/2026-12-28-pbqp-geometry/races)
The companion shows why ideal rounds and real batch throughput can
rank schedules differently. It also checks how much changes if a
neighboring channel or a previous fit supplies the order.

[Matched races](parts/matched.tex) · [Queue and isolated calls](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/matched/README.md)

Check 23 retains the volume order inside every race, enumerates
all possible backup groups and recomputes paired timings from
the same 33 graphs per decoder.

[Representation and order](parts/separation.tex) · [Parallel schedules and full export](parts/export.tex) · [Paired records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export)

**Check the full comparisons.** Use `python3 -B scripts/pbqp_export_check.py reports/statistics/2026-12-28-pbqp-export` at the paired revision above.

[New calibration comparison](figures/confirm.tex) · [Methods and paired timings](parts/export.tex)

[Two hosts running both decoders](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export/crossover) · [Companion table](parts/parallelism.tex) · [Verification archive](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/verification-archives.md)

Each solver comparison reproduced byte-identical files on its own host.
Regenerating costs and outputs from the same pictures on a different
host changed both digests. The replay separates these two checks.

[Run the exact solver on 66 compact graphs](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/f30e7f1bd7b2bcee68f0823d2787a71d4e381857/reports/statistics/2026-12-28-pbqp-geometry/compact).
The replay uses NumPy and a C++ compiler. It requires no model weights
or downloads from the upstream decoder repository.
The [one-core trial](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/f30e7f1bd7b2bcee68f0823d2787a71d4e381857/reports/statistics/2026-12-28-pbqp-geometry/compact#one-logical-processor-three-solvers)
also includes the two graphs where reduced triples ran faster.
The companion separates runs on the initial pilot, archived graphs
and changed calibration images.

[Export a decoder and interpret its rounding audit](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/pbqp-certified-export.md) ·
[Certificate](parts/corrections.tex) · [Search trees](figures/separation.tex)

## Verification and local search

[When all nine labels must change](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export/radii) · [Interaction bound](parts/verification.tex)

[Beam width and exact search](parts/beam.tex) · [Costs and verification](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-geometry/races/beams/README.md)

Check 15 uses a separate calibration run. The same image identifiers
do not imply identical cost tables. Even the best of 20 beam settings
per graph misses 38 and 33 integer minima. Approximate search is
faster when a proof is unnecessary.

[Selective verification](parts/limits.tex) · [Local agreement and quotas](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export/consensus) · [Limited search](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-pbqp-export/discovery)

Checks 19–21 distinguish agreement after local search, selection for
exact verification and the gap between finding and proving a minimum.
These comparisons use separate fits. Compare methods within each fit.

Check 24 verifies gains against the published RGB images for two
disjoint sets of 250 latents and computes the separate deviations
from the FP32 decoder. To regenerate all eight paired intervals,
run `python -B scripts/pbqp_reference_check.py --bootstrap` in the
extracted verification archive with NumPy 2.5.4.

## Supporting results

The following results document the development of the decoder application. Each comparison uses its own calibration data and solver revision. The linked studies preserve the earlier evidence.

**Check the earlier controls.** At [this experiment revision](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-applications), run `python3 -B scripts/pbqp_check_results.py` with Python 3.10 or later. The [script](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/scripts/pbqp_check_results.py) uses only the standard library and archived results. It also separates total savings from losses and tests the influence of removing each image in turn. It does not rerun inference or the search.

**Export baselines.** The [complete export comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-repeated) shows faster fitting at identical assignments and bytes against projection and split search. [Dominance pruning](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-reductions) also helps the split search. The earlier records retain the original fixed-loop comparison. The manuscript also reports the reduced search. [Parallel orders](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-parallel) share the work of constructing new proposals. The [command-line example](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-reader) fits and applies a complete file.

**Joint decisions.** An [independent census](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-census) checked every assignment for the 264 archived problems. [Nine real counterexamples](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-distance) give the distances to the nearest strict improvements. One of these filters needs eight changes for a strict improvement.

**File selection.** Read the [third](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-third) and [fourth](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-domain) complete shards together. The sign of the gain in image MSE changed across fits. The [two-position and refitting controls](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-challengers) document where local search is competitive. The [backend intervention](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-backend) and [matched inputs](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-choice) show why changing the image set alone cannot explain the reversal. Full checks are in [verification](parts/verification.tex).

**Independent selection test.** The [fifth-shard test](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-prospective) selected one file on eight unlabeled inputs and tested it on 120 other images. Pair descent on generator crops beat pair descent on photos by 5.55%. Both candidate lists picked the same file. The extra exact fits did not pay for themselves in that decision. See the [ranking diagram](figures/selection.tex) in the companion.

**Limits.** [The second shard](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-confirmation) isolates dictionary switches. Its 2.77% result is conditional on the original calibration. [Refitting](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-stability) preserves the advantage over uniform formats but does not support a reliable advantage over local switching. The [integer corrections](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-guides) protect the discrete optimum even with a coarse guide. They do not guarantee lower final image error.

1. [Which code should be selected?](parts/quartet.tex) The [triangular bound](figures/bound.tex) prunes a prefix when later entries cannot repair its error. The [matched measurements](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-tree) cover 608,256 decisions. Keep preparation and execution times separate.
2. [Which output should be preserved?](parts/runtime.tex) The [feedback comparison](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-feedback) isolates code geometry and remaining real weights. A sparse alternative wins on TAESD3 source MSE.
3. [How is the file executed?](parts/expansion.tex) The [integer expansion study](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-grid) distinguishes file length, resident weights and unpacking cost.
4. [Which schedules expose independent tasks?](parts/export.tex) Separate the benefit of the bound from the benefit of additional workers.
5. [How well do fixed codes transfer?](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/97dd1a21eb3de16ea0d27edfd8ac80d4ba35d18a/reports/statistics/2026-12-27-pbqp-generated) The same budget gives a closer preview of 64 generated outputs. This result uses a separate export. It does not time the generator.
6. [Which taps should switch?](parts/switching.tex) With the sign of a positive step as a tag, [joint selection](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-taps) improves on independent changes in 96 additional previews. The interval against per-channel selection includes zero.
7. [What limits export?](parts/spatial.tex) Correcting [displacement products at the image boundary](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-moments) avoids explicit patches. Measure [the complete writer](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-batching) against the batched control.
8. [Can a rounded factor preserve the exact integer optimum?](parts/export.tex) The [signed remainder identity](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-squares) preserves all 4,224 assignments. The [rotation study](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-rotations) tests when this effort gives a closer image. Its motivating [allocation experiment](parts/reallocation.tex) shows why the order matters.

- [Escape paths](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-escape) bound the cost of leaving decoder pair minima and distinguish an improving endpoint from a sequence of intermediate moves.

- [Complete files](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/b39869ea84a73db225c54a1e506856217b4fb94b/reports/statistics/2026-12-27-pbqp-packet) compare the same 35 convolutions and the same reader at identical bytes. The [earlier calibration](parts/expansion.tex) uses independent steps.
- [Transfer without retuning](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/8a625f44fe8f1a9ed69278b4fbda3f1d2eb11114/reports/statistics/2026-12-27-pbqp-native-size) tests both files at native Kodak sizes. [Shortcut and bias controls](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/8a625f44fe8f1a9ed69278b4fbda3f1d2eb11114/reports/statistics/2026-12-27-pbqp-target) isolate the effect of optimizing the codes after correcting mean error.
- [Four-weight representation and search](parts/quartet.tex) · [matched test](parts/weight-results.tex) · [per-image results](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/fa7ec477a43aa1c04f843a15774b0867518ffb93/reports/statistics/2026-12-27-pbqp-quartet).
- [Matched timing and arithmetic controls](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/9a9a820ba3d8fe9c53acc65a21d899d226ea9ac5/reports/statistics/2026-12-27-pbqp-prefix) verify identical work separately from numerical drift under a changed calibration environment.
- [What needs to be optimized jointly?](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/4e0330d44c76a50c6866e7cb092f3819260a1afc/reports/statistics/2026-12-27-pbqp-coupling) contrasts the full update with a fixed family for each group and with simultaneous independent proposals.
- [Integer decoder](parts/runtime.tex) · [CPU path](figures/runtime.tex) · [paired measurements](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/4e0330d44c76a50c6866e7cb092f3819260a1afc/reports/statistics/2026-12-27-pbqp-runtime) including the faster oneDNN comparison and the failed pilot.
- [Figure styles](figures/style.tex) apply to all original TikZ diagrams. The [objective](parts/objective.tex) and [reductions](parts/method.tex) use the same numerical instance.

## Rebuild and update

Run `make -C publications/pavt-pbqp` from the repository root.
The three targets share the same sources and keep the evidence separate.

- `publications/pavt-pbqp.pdf` is the article in the review layout.
- `publications/pavt-pbqp-ccis.pdf` uses the checksum-pinned Springer LLNCS class.
- `publications/pavt-pbqp-evidence.pdf` contains supplementary controls.

The first proceedings build uses curl and sha256sum to obtain the CTAN
class. Confirm the corresponding author and approved contact details
before submission. Use the manuscript workflow
to inspect rendered pages and the final pass log. All graphics originate
from the equations or linked records. For each revised claim change its
source file, the corresponding gate and the pinned evidence in the same PR.
Keep program code, large data and per-run outputs out of this directory.
Check the final template and author fields against the instructions
from the [INTELS author portal](https://intels-conf.ru/welcome/submission-and-registration/)
or the [PCT author site](https://pavt.susu.ru/2027/attendees/authors.html) before submission.

## Source archive

The proof job produces a separate source ZIP for the article, proceedings edition and supporting experiments.
Use the entry file specified in `BUILD.txt`. A clean build with the
listed TeX packages needs no class download. The workflow compares
extracted text and a rendering of every page with the original build.
The source archive excludes reviewer notes and build logs.
