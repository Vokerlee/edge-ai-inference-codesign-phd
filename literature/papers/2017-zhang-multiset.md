# Multiset Combinatorial Batch Codes

- Citation key `zhang2017multiset`.
- Hui Zhang, Eitan Yaakobi and Natalia Silberstein, [arXiv:1701.02708](https://arxiv.org/abs/1701.02708), 2017.
- Reviewed 31 December 2026. [Manuscript](https://arxiv.org/pdf/1701.02708), Definition 2 and Theorem 3(iv).

A request can repeat a stored item up to a specified multiplicity.
Each server may supply at most one entry in the unit-read model.
For eight servers, eight types, eight requests and multiplicity two,
the exact minimum of 40 stored copies follows from Theorem 3(iv).

## Use at an accelerator boundary

Identify servers with lanes and items with resident weight groups.
The static result already prices all one-result requests of up to
eight tasks. The [tile argument](../../notes/core/when-one-output-determines-the-entire-digit-array.tex)
extends service to successive pairs without requiring arbitrary
unions of two such requests. It uses freedom to choose which tasks
of the longer result are executed now. The batch-code bound alone
does not specify readiness, write order or the number of open sums.
