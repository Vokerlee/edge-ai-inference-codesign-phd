# Parallel PBQP Search for Compact Neural Image Decoders

**Ivan Shumakov, Roman Glaz** · PCT 2027 · Working manuscript. Preserve this
order in the conference form, title page, running head and metadata.

## Start here

The [English submission abstract](submission-en.txt) and [manuscript](article.tex) lead with
the 524,108-byte decoder files and parallel code selection. The
[companion](evidence.tex) preserves the earlier controls and device analysis.

**Check the numbers.** At [this experiment revision](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-applications), run `python3 -B scripts/pbqp_check_results.py` with Python 3.10 or later. The [script](https://github.com/Vokerlee/tensor-inference-experiments/blob/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/scripts/pbqp_check_results.py) uses only the standard library and archived results. It also separates total savings from losses and tests the influence of removing each image in turn. It does not rerun inference or the search.

**What can be claimed?** The [complete export comparison](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-repeated) shows faster fitting at identical assignments and bytes against projection and split search. [Dominance pruning](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-reductions) also helps the split search. The main result retains the original fixed-loop comparison. [Parallel orders](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-parallel) share the work of constructing new proposals. The [command-line example](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-reader) fits and applies a complete file.

**Why solve a joint problem?** An [independent census](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-census) checked every assignment for the 264 archived problems. [Nine real counterexamples](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-distance) give the distances to the nearest strict improvements. Figure 6 uses two of these records, including a real filter that needs eight changes.

**Which file should someone use?** Read the [third](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-third) and [fourth](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-domain) complete shards together. The sign of the gain in image MSE changed across fits. The [two-position and refitting controls](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-challengers) document where local search is competitive. The [backend intervention](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-backend) and [matched inputs](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-choice) show why changing the image set alone cannot explain the reversal. Full checks are in [verification](parts/verification.tex).

**Which file would we deploy?** The [fifth-shard test](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-prospective) selected one file on eight unlabeled inputs and tested it on 120 other images. Pair descent on generator crops beat pair descent on photos by 5.55%. Both candidate lists picked the same file. The extra exact fits did not pay for themselves in that decision. See the [ranking diagram](figures/selection.tex) in the companion.

**Limits.** [The second shard](https://github.com/Vokerlee/tensor-inference-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-confirmation) isolates dictionary switches. Its 2.77% result is conditional on the original calibration. [Refitting](https://github.com/Vokerlee/tensor-inference-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-stability) preserves the advantage over uniform formats but does not support a reliable advantage over local switching. The [integer corrections](https://github.com/Vokerlee/tensor-inference-experiments/tree/614cae50b7e6f9ef33f346385906ccfc865255d8/reports/statistics/2026-12-27-pbqp-guides) protect the discrete optimum even with a coarse guide. They do not guarantee lower final image error.

1. [Which code should be selected?](parts/quartet.tex) The [triangular bound](figures/bound.tex) prunes a prefix when later entries cannot repair its error. The [matched measurements](https://github.com/Vokerlee/tensor-inference-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-tree) cover 608,256 decisions. Keep preparation and execution times separate.
2. [Which output should be preserved?](parts/runtime.tex) The [feedback comparison](https://github.com/Vokerlee/tensor-inference-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-feedback) isolates code geometry and remaining real weights. A sparse alternative wins on TAESD3 source MSE.
3. [How is the file executed?](parts/expansion.tex) The [integer expansion study](https://github.com/Vokerlee/tensor-inference-experiments/tree/76aed1965875e12ebde96ae2ca2849fb0ca5c64d/reports/statistics/2026-12-27-pbqp-grid) distinguishes file length, resident weights and unpacking cost.
4. [What if the budget is shared?](parts/profiles.tex) The activation problem has an exact solver for an approximate objective.
5. [How well do fixed codes transfer?](https://github.com/Vokerlee/tensor-inference-experiments/tree/97dd1a21eb3de16ea0d27edfd8ac80d4ba35d18a/reports/statistics/2026-12-27-pbqp-generated) The same budget gives a closer preview of 64 generated outputs. This result uses a separate export. It does not time the generator.
6. [Which taps should switch?](parts/switching.tex) With the sign of a positive step as a tag, [joint selection](https://github.com/Vokerlee/tensor-inference-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-taps) improves on independent changes in 96 additional previews. The interval against per-channel selection includes zero.
7. [What limits export?](parts/spatial.tex) Correcting [displacement products at the image boundary](https://github.com/Vokerlee/tensor-inference-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-moments) avoids explicit patches. Measure [the complete writer](https://github.com/Vokerlee/tensor-inference-experiments/tree/612bd79548e510d75cc5f1e6dd3c6a6fb07a6aab/reports/statistics/2026-12-27-pbqp-batching) against the batched control.
8. [Can a rounded factor preserve the exact integer optimum?](parts/recombination.tex) The [signed remainder identity](https://github.com/Vokerlee/tensor-inference-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-squares) preserves all 4,224 assignments. The [rotation study](https://github.com/Vokerlee/tensor-inference-experiments/tree/da1ba71040143b690a024a9fbea2b4955875ea38/reports/statistics/2026-12-27-pbqp-rotations) tests when this effort gives a closer image. Its motivating [allocation experiment](parts/reallocation.tex) shows why the order matters.

## Supporting results

- [Kernel and precision selection](parts/kernel-choice.tex) compares complete inference plans on [MobileNetV2](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-mobile) and [ResMLP-12](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-axis). Pricing copies beats independent selection on MobileNetV2. A precision-first control recovered every joint plan on both networks.
- [Escape paths](https://github.com/Vokerlee/tensor-inference-experiments/tree/a39afd53501b3c44e105a41c1f5551f9bb10b7e0/reports/statistics/2026-12-27-pbqp-escape) bound the cost of leaving decoder pair minima and distinguish an improving endpoint from a sequence of intermediate moves.

- [Complete files](https://github.com/Vokerlee/tensor-inference-experiments/tree/b39869ea84a73db225c54a1e506856217b4fb94b/reports/statistics/2026-12-27-pbqp-packet) compare the same 35 convolutions and the same reader at identical bytes. The [earlier calibration](parts/expansion.tex) uses independent steps.
- [Transfer without retuning](https://github.com/Vokerlee/tensor-inference-experiments/tree/8a625f44fe8f1a9ed69278b4fbda3f1d2eb11114/reports/statistics/2026-12-27-pbqp-native-size) tests both files at native Kodak sizes. [Shortcut and bias controls](https://github.com/Vokerlee/tensor-inference-experiments/tree/8a625f44fe8f1a9ed69278b4fbda3f1d2eb11114/reports/statistics/2026-12-27-pbqp-target) isolate the effect of optimizing the codes after correcting mean error.
- [Single budget](https://github.com/Vokerlee/tensor-inference-experiments/tree/b39869ea84a73db225c54a1e506856217b4fb94b/reports/statistics/2026-12-27-pbqp-single) and [full curves](parts/profiles.tex) distinguish the cost of one request from a complete sweep.
- [Four-weight representation and search](parts/quartet.tex) · [matched test](parts/weight-results.tex) · [per-image results](https://github.com/Vokerlee/tensor-inference-experiments/tree/fa7ec477a43aa1c04f843a15774b0867518ffb93/reports/statistics/2026-12-27-pbqp-quartet).
- [Matched timing and arithmetic controls](https://github.com/Vokerlee/tensor-inference-experiments/tree/9a9a820ba3d8fe9c53acc65a21d899d226ea9ac5/reports/statistics/2026-12-27-pbqp-prefix) verify identical work separately from numerical drift under a changed calibration environment.
- [What needs to be optimized jointly?](https://github.com/Vokerlee/tensor-inference-experiments/tree/4e0330d44c76a50c6866e7cb092f3819260a1afc/reports/statistics/2026-12-27-pbqp-coupling) contrasts the full update with a fixed family for each group and with simultaneous independent proposals.
- [Integer decoder](parts/runtime.tex) · [CPU path](figures/runtime.tex) · [paired measurements](https://github.com/Vokerlee/tensor-inference-experiments/tree/4e0330d44c76a50c6866e7cb092f3819260a1afc/reports/statistics/2026-12-27-pbqp-runtime) including the faster oneDNN comparison and the failed pilot.
- [Shared activation budget](parts/activation.tex) and [register control](parts/registers.tex) distinguish fitted objectives and executable changes.
- [Figure styles](figures/style.tex) apply to all original TikZ diagrams. The [objective](parts/objective.tex) and [reductions](parts/method.tex) use the same numerical instance.

- [Storage profiles](parts/profiles.tex) give a bound for each allocation of the budget among groups. [Parallel solver](https://github.com/Vokerlee/tensor-inference-experiments/tree/283ee60be04ddd4a60d6e40e46509a4a4dc92d26/reports/statistics/2026-12-27-pbqp-profiles), [independent verification](https://github.com/Vokerlee/tensor-inference-experiments/tree/283ee60be04ddd4a60d6e40e46509a4a4dc92d26/reports/statistics/2026-12-27-pbqp-envelope) and [held-out comparison with additive selection](https://github.com/Vokerlee/tensor-inference-experiments/tree/283ee60be04ddd4a60d6e40e46509a4a4dc92d26/reports/statistics/2026-12-27-pbqp-uniform).

- [Precision exchanges](parts/exchanges.tex) filter equal-volume assignments before parallel traversal. [Runs and complete plans](https://github.com/Vokerlee/tensor-inference-experiments/tree/84a8caa61bcf40c03970a526e696f0c16c1b1482/reports/statistics/2026-12-27-pbqp-domains).
- [Compiler scheduling](parts/schedule.tex) connects a change before allocation to [machine code and full decoder measurements](https://github.com/Vokerlee/tensor-inference-experiments/tree/37152da3e1dd4ec44298b38a445bfd782cb9e527/reports/statistics/2026-12-27-pbqp-deploy).
- [Register exchanges](parts/applications.tex) recover two additional exact solutions on captured LLVM graphs. [Archived graphs and standalone checker](https://github.com/Vokerlee/tensor-inference-experiments/tree/ea8740e2a532d7544ea1fe82b943e67362dd711f/reports/statistics/2026-12-27-pbqp-registers).

[Indexed volume search](parts/frontier.tex) provides the earlier comparison.
The [full curves](https://github.com/Vokerlee/tensor-inference-experiments/tree/ef31e29fc87535de94853a30a158bad749141e62/reports/statistics/2026-12-27-pbqp-frontier)
and [paired Kodak evaluation](https://github.com/Vokerlee/tensor-inference-experiments/tree/228001e89080e39e0623884a664ea643ebf4a8bb/reports/statistics/2026-12-27-pbqp-kodak)
are separate measurements of search cost and application behavior.

1. [Manuscript abstract](parts/abstract.tex) and [problem](parts/problem.tex)
   introduce one objective and three applications.
2. [Method](parts/method.tex) distinguishes the existing CUDA implementation
   from the batch acceptance identity. The [blocker rule](parts/screening.tex) is in the companion.
3. [Application evidence](parts/applications.tex) and the [pinned experiment
   group](https://github.com/Vokerlee/tensor-inference-experiments/tree/d95ca0f589a3ea4e332dd4bff0cd3a530149226c/reports/statistics/2026-12-27-pbqp-applications)
   record the CPU pilots, including the negative decoder result.
4. [Device work](parts/dispatch.tex) separates encodings with identical
   assignment sets. [Launch inputs and code](https://github.com/Vokerlee/tensor-inference-experiments/tree/7864d303af4dec3dfcdc3deeb0b52bacf0118512/reports/statistics/2026-12-27-pbqp-dispatch)
   include the scoped CPU test and the optional GPU replay.
5. [Evaluation](parts/evaluation.tex) summarizes the achieved results and limits. [Source audit](parts/prototype.tex) explains the CUDA baseline. [Evidence checklist](checks.md) defines the release gates.

## Scope of this revision

The old register datasets supply no observations. The starting points are
the [solver implementation](https://github.com/Zararest/GPU/tree/00da1448c06d542bdb48e007cc2b026c4e8c2e40/PBQP)
and the [compiler branch](https://github.com/Vokerlee/llvm-project-experiments/tree/pavt-2027-pbqp).
The timing pilot uses LLVM 18.1.3. The captured allocation graphs use an assertion-enabled LLVM 24 development build. Neither experiment measures GPU execution.

## Rebuild and update

Run `make -C publications/pavt-pbqp` from the repository root.
The main PDF is `publications/pavt-pbqp.pdf`. The detailed controls are in `publications/pavt-pbqp-evidence.pdf`. Use the manuscript workflow
to inspect rendered pages and the final pass log. All graphics originate
from the equations or linked records. For each revised claim change its
source file, the corresponding gate and the pinned evidence in the same PR.
Keep program code, large data and per-run outputs out of this directory.
The neutral article class is for review. Recheck the [conference instructions](https://pavt.susu.ru/2027/)
and [submission form](https://easychair.org/conferences/?conf=pct2027)
before applying the final template.
