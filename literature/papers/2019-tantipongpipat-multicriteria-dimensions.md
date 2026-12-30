# Multi-Criteria Dimensionality Reduction with Applications to Fairness

- Citation key `tantipongpipat2019multicriteria`
- U. Tantipongpipat, S. Samadi, M. Singh, J. H. Morgenstern and S. Vempala, NeurIPS 2019
- [Proceedings](https://papers.neurips.cc/paper_files/paper/2019/hash/2201611d7a08ffda97e3e8c6b667a1bc-Abstract.html) · [Extended text](https://arxiv.org/abs/1902.11281)
- Focused review on 2026-12-30 of the introduction, Theorem 1.2 and extreme point argument in the extended text. No reproduction.

## The relevant comparison

Several criteria can share one low-dimensional subspace. The authors
optimize simultaneous objectives and analyze the rank of extreme
solutions to a semidefinite relaxation. In particular, two-group
Fair-PCA admits an exact solution through that relaxation.

In a linear memory model a similar relaxation arises when several
future readers must use one early observation. Its fractional solution
is not automatically a projection on a single group of hardware lanes.
An implementation argument must identify what can be split among
channels, how the reader combines their errors and whether a shared
instruction can realize the split. Real dimensions alone also give
no fixed-size representation for quantized data.

[Observation before a late reader](../../research/results.md#the-price-of-repairing-a-shared-error)
