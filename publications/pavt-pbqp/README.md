# Parallel PBQP Solving for Register Allocation and Neural Network Inference

**Ivan Shumakov, Roman Glaz** · PCT 2027 · Working manuscript. Preserve this
order in the conference form, title page, running head and metadata.

## Start here

The [English submission abstract](submission-en.txt) uses the later
[resolution-budget comparison](https://github.com/Vokerlee/tensor-inference-experiments/tree/011e4731af8858680a9a0a0a4792fb55fd77a3da/reports/statistics/2026-12-27-pbqp-stages).
The manuscript below still describes the initial pilots. Compare
exact group against exact block on the same host for the percentages.
Row counts measure pruning. Complete timings include table preparation.

1. [Manuscript abstract](parts/abstract.tex) and [problem](parts/problem.tex)
   introduce one objective and three applications.
2. [Method](parts/method.tex) distinguishes the existing CUDA implementation
   from the batch acceptance identity and blocker rule.
3. [Application evidence](parts/applications.tex) and the [pinned experiment
   group](https://github.com/Vokerlee/tensor-inference-experiments/tree/d95ca0f589a3ea4e332dd4bff0cd3a530149226c/reports/statistics/2026-12-27-pbqp-applications)
   record the CPU pilots, including the negative decoder result.
4. [Evaluation](parts/evaluation.tex) separates pending parallel comparisons
   from observations. [Evidence checklist](checks.md) defines the release gates.

## Scope of this revision

The old register datasets supply no observations. The starting points are
the [solver implementation](https://github.com/Zararest/GPU/tree/00da1448c06d542bdb48e007cc2b026c4e8c2e40/PBQP)
and the [compiler branch](https://github.com/Vokerlee/llvm-project-experiments/tree/pavt-2027-pbqp).
The compiler pilot in this revision uses LLVM 18.1.3. Never attribute those
timings to a different toolchain or to the CUDA solver. A single measured
host per workload does not establish hardware portability.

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
