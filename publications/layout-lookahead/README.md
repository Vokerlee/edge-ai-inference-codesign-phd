# How Much Lookahead Does Optimal Kernel Selection Require?

[Abstract](submission-en.txt) · [Manuscript](article.tex) ·
[Decision theorem](parts/decisions.tex) · [Implementation](parts/compiler.tex) ·
[Evaluation](parts/experiments.tex) · [Cross-profile test](parts/compatibility.tex)

A dispatcher receives externally specified precision requests and selects
kernels. Two layouts are possible at each boundary. The primary result
concerns the earliest information sufficient to match the offline optimum
for every request. Optimality is relative to an additive cost table.

## Build and evidence

Run `make -C publications/layout-lookahead` from the repository root.
This requires GNU Make, curl, sha256sum, latexmk, pdfLaTeX, TikZ and
booktabs. The first build retrieves a checksum-pinned Springer LLNCS
class from CTAN. To use the same release offline, place the verified
class in `build/llncs.cls`. The output is `publications/layout-lookahead.pdf`.
The proof workflow also checks the log and exports page previews.

- [Captured prices and full inference](https://github.com/Vokerlee/tensor-inference-experiments/tree/5abe4329d0be9020551711b728e2fa147a377998/reports/statistics/2026-12-28-layout-lookahead)
- [Certificates, exact counts and native latency](https://github.com/Vokerlee/tensor-inference-experiments/tree/5abe4329d0be9020551711b728e2fa147a377998/reports/statistics/2026-12-28-layout-dispatch)

The count over all words is separate from the benchmark on seeded words.
The native dispatcher timings exclude neural computation. The full model
replay measures execution of selected routes, including conversions.
