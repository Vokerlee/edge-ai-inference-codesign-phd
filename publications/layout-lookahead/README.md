# How Much Lookahead Does Optimal Kernel Selection Require?

[Abstract](submission-en.txt) · [Manuscript](article.tex) ·
[Decision theorem](parts/decisions.tex) · [Implementation](parts/compiler.tex) ·
[Evaluation](parts/experiments.tex) · [Cross-profile test](parts/compatibility.tex)

A dispatcher receives externally specified precision requests and selects
kernels. Two layouts are possible at each boundary. The primary result
concerns the earliest information sufficient to match the offline optimum
for every request. Optimality is relative to an additive cost table.

[Choose a layout before revealing a flag](https://github.com/Vokerlee/tensor-inference-experiments/blob/31ddad175e7cf4a15c32bb0ec00796606de00f5a/docs/layout-flag.html) · [Verification archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/31ddad175e7cf4a15c32bb0ec00796606de00f5a/docs/verification-archives.md)

[Sensitivity to timing changes](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/drift) · [Margin proof](parts/compatibility.tex)

With one thread, one request of preview reaches the best possible
margin for a common multiplier per ResMLP block. Varying individual
prices gives a much smaller margin. The threshold is defined by the
original fixed-weight budget. It does not predict actual timing drift.

[Shared release barriers](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/calendar)
change which flags are necessary. Under separated releases the last
two blocks suffice to derive exact completion loss for the measured
profiles. The linked report derives a deadline recursion for arbitrary
release calendars and finite word sets.

[First launch thresholds](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch#when-to-launch-the-first-kernel) ·
[Stream requests and inspect the first incompatible pair](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch#when-does-a-small-number-of-precision-changes-force-a-wait).
Only Python is needed for this replay. The change budget counts
individual product precisions and is distinct from lookahead in blocks.

The [queue census](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch#how-much-work-can-remain-in-the-queue)
counts the delay without storing observed masks. In ResMLP 2 B, 28 of
37 words within one precision change of all FP32 still require delay
three. All 37 words around all INT8 permit immediate decisions. These
are counts of admissible words, not observed traffic.

[Find the exact lead required for each precision flag](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/advance)
when the controller can publish flags separately. The one-thread B
example needs only the block 5 token-mixing flag at block 4.
[Execute both paths](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/advance/execution). On the two witness words the fourth kernel changes between 18 and 22.

[Later measurements and live replay](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/chronology)
check all-word agreement with an offline planner and show where
fitted bounds stop applying.

[Compile and verify the streaming kernel dispatcher](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/controllers)
for any fixed interpolation of the two captures. This record includes
the live input command, the byte format and the scope of the guarantee.

[One- and two-word certificates against fixed price mixtures](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/mixtures)
compare shared dispatch with an offline competitor allowed favorable ties.

[Two unknown price profiles](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch/hidden)
give different guarantees for shared layouts and shared kernels. In
two-thread ResMLP, two words that agree on ten requests force opposite
layouts after block three. A standalone check enumerates every layout
route for those words. The scope is a pair of finite price tables.

## Build and evidence

Run `make -C publications/layout-lookahead` from the repository root.
This requires GNU Make, curl, sha256sum, latexmk, pdfLaTeX, TikZ and
booktabs. The first build retrieves a checksum-pinned Springer LLNCS
class from CTAN. To use the same release offline, place the verified
class in `build/llncs.cls`. The output is `publications/layout-lookahead.pdf`.
The proof workflow also checks the log and exports page previews.

- [Captured prices and full inference](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-lookahead)
- [Certificates, exact counts and native latency](https://github.com/Vokerlee/tensor-inference-experiments/tree/31ddad175e7cf4a15c32bb0ec00796606de00f5a/reports/statistics/2026-12-28-layout-dispatch)

The count over all words is separate from the benchmark on seeded words.
The native dispatcher timings exclude neural computation. The full model
replay measures execution of selected routes, including conversions.

## Source archive

The proof job produces a source ZIP for the proceedings article.
Use the entry file specified in `BUILD.txt`. A clean build with the
listed TeX packages needs no class download. The workflow compares
extracted text and a rendering of every page with the original build.
The source archive excludes reviewer notes and build logs.
