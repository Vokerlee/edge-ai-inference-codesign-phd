# An Algorithm to Compute the Nearest Point in the Lattice A_n^*

- Citation key `mckilliam2008projectedgrid`.
- Robby G. McKilliam, I. Vaughan L. Clarkson and Barry G. Quinn.
- [Author manuscript](https://arxiv.org/abs/0801.1364v2), 30 September 2008.
  [Primary text](https://arxiv.org/pdf/0801.1364), projection definition,
  Lemma 2, equations (5) and (6) and nearest-point algorithm.
  Focused reading on 27 December 2026.

## Existing construction

Projecting integer vectors orthogonally to the all-ones vector
gives the dual root lattice. A nearest Euclidean point comes
from rounding a common shift. Sorting fractional offsets and
scoring consecutive prefix increments reduces the search to a
linear number of candidates after sorting.

## Transfer

The [shared value sum](../../notes/core/what-one-shared-value-sum-adds-to-a-matrix-product.tex)
implements this projection on the error of probability coefficients.
The search itself is a known control. The finite signed input
obstruction, the worst output norm, feasible lane limits and the
restriction to two row choices require separate arguments.
