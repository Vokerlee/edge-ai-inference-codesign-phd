# Evidence and submission checklist

This is a release checklist. A test requirement remains open until its
artifact is linked. A method description alone cannot close a measurement.
Identifiers allow the authors to reconcile the earlier reviews without
publishing correspondence.

## Claims and controls

| Gate | Required evidence | Current scope |
|---|---|---|
| R1 science, R3.1–3 | Specify the parallel work, dependence and practical decision | [Batch correction and hard-conflict screen](parts/method.tex). Retain the identifier graph and pass sequence as antecedents. No CUDA timing claim. |
| R1 CPU suggestion, R3.2 and R3.4 | One thread, multicore and GPU with matched policy and budgets, plus a native solver | [CPU controls](parts/applications.tex). The [exchange filter](parts/exchanges.tex) has one- and four-thread results and an exhaustive oracle. The [allocator replay](parts/applications.tex) has independent certificates for all 20 recorded rounds. CUDA compilation and host scoring pass. Device execution remains open. |
| R1 sample, R3.3–4 | Disclose selection frame, failures, coverage and why each sample was chosen | All 13 matching XNNPACK C kernels and named decoder inputs. The [compiled comparison](parts/schedule.tex) covers 65 shapes, 1,992 FMA3 input cases and a 30-convolution decoder replay. Historical function counts are excluded. The structural degree experiment and 518 register attempts are reported separately from native LLVM passes. |
| R2.1–3, R2.5 | Distinguish formulating, solving and running. Define objective, minimizer, domains and option indices. Remove unused vertices | [Problem](parts/problem.tex). |
| R2.4, R2.6–8, R2.12 | One referenced numerical example with vector and matrix costs. Explicit removal of isolated vertices, message direction and conditional recovery | [Example](parts/problem.tex) and [reduction rules](parts/method.tex). The [R1 and R2 panels](figures/reductions.tex) use the [same numerical instance](figures/choice.tex), show the cost additions and preserve the conditional recovery choices. |
| R1 loops, R2.10, R2.13 | Separate deterministic R0/R1/R2 and heuristic RN. Explain why R1 appears twice and show the actual stop test | [Pass sequence](parts/method.tex). R2 absent from the prototype. Do not equate terminal RN with exhaustive enumeration. |
| R2.11, R2.14 | Explain memory indirection, degree scan, inactive vertices and small-graph costs | [Source audit](parts/evaluation.tex). Measure the scan and test active-only min/max policies. |
| R2.16, R3.4 | Record CPU, GPU, OS, compiler, host threads, blocks, launch sizes, device limits, clocks, candidate caps, synchronization and seeds | Host information and CPU histories are linked. Before a portability claim, repeat matched cases on distinct recent hardware families and disclose vendor coverage. |
| R2.18, R3.3–4 | Report both aggregate gains and losses, signed net, ties, extreme losses and failures. Analyze by structural features. Show paired uncertainty and size-dependent crossover | [Budget search](parts/frontier.tex) reports paired bootstrap intervals, a four-thread control and complete verification on two decoders. [Profile refinement](parts/profiles.tex) separates the algorithm ratio from parallel speedup and checks 7,280 points. A solver scaling claim requires per-instance assignments, complete time and quality-matched baselines. |
| R2 presentation 3, R3.2 | Compare dense IDs with sparse storage. Isolate transfers, shared-memory staging, host orchestration and copy-back | [Transfer accounting](parts/dispatch.tex) compares exact packed sizes, host preparation, merging and static resources. Device measurements and a shared-memory ablation remain open. |
| R2 presentation 2 and 4, R3.2–4 | Link the exact subdirectory and source revisions. Compare with current search and compiler methods | [Sources](parts/references.tex) and [replay index](README.md). Provide a machine-readable assignment per new run. |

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
