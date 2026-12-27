# ParLS-PBO: A Parallel Local Search Solver for Pseudo Boolean Optimization

- Citation key: `chen2024parls`.
- Zhihan Chen, Peng Lin, Hao Hu and Shaowei Cai. CP 2024.
  [Proceedings](https://doi.org/10.4230/LIPIcs.CP.2024.5).
  Scope: abstract and method summary.

The solver shares feasible assignments through a pool across search
threads. This gives a parallel baseline concept for discrete optimization.
Independent searches that exchange solutions have different synchronization
costs from threads evaluating changes to one incumbent. Compare elapsed
time to the same objective and include the communication cost. The
paper concerns pseudo-Boolean optimization, with no LLVM speed claim.