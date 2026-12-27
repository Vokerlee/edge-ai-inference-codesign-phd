# Application-Specific Reductions for Parallel PBQP Search in Neural Network Inference

**Ivan Shumakov, Roman Glaz** · PCT 2027 · Working manuscript. Preserve this
order in the conference form, title page, running head and metadata.

## Start here

The [English submission abstract](submission-en.txt) reports the profile search and its limits.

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
   from the batch acceptance identity and blocker rule.
3. [Application evidence](parts/applications.tex) and the [pinned experiment
   group](https://github.com/Vokerlee/tensor-inference-experiments/tree/d95ca0f589a3ea4e332dd4bff0cd3a530149226c/reports/statistics/2026-12-27-pbqp-applications)
   record the CPU pilots, including the negative decoder result.
4. [Device work](parts/dispatch.tex) separates encodings with identical
   assignment sets. [Launch inputs and code](https://github.com/Vokerlee/tensor-inference-experiments/tree/7864d303af4dec3dfcdc3deeb0b52bacf0118512/reports/statistics/2026-12-27-pbqp-dispatch)
   include the scoped CPU test and the optional GPU replay.
5. [Evaluation](parts/evaluation.tex) separates pending GPU comparisons
   from observations. [Evidence checklist](checks.md) defines the release gates.

## Scope of this revision

The old register datasets supply no observations. The starting points are
the [solver implementation](https://github.com/Zararest/GPU/tree/00da1448c06d542bdb48e007cc2b026c4e8c2e40/PBQP)
and the [compiler branch](https://github.com/Vokerlee/llvm-project-experiments/tree/pavt-2027-pbqp).
The timing pilot uses LLVM 18.1.3. The captured allocation graphs use an assertion-enabled LLVM 24 development build. Neither experiment measures GPU execution.

## Rebuild and update

Run `make -C publications/pavt-pbqp` from the repository root.
The output is `publications/pavt-pbqp.pdf`. Use the manuscript workflow
to inspect rendered pages and the final pass log. All graphics originate
from the equations or linked records. For each revised claim change its
source file, the corresponding gate and the pinned evidence in the same PR.
Keep program code, large data and per-run outputs out of this directory.
The neutral article class is for review. Recheck the [conference instructions](https://pavt.susu.ru/2027/)
and [submission form](https://easychair.org/conferences/?conf=pct2027)
before applying the final template.
