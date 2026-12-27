# Short-Dot: Computing Large Linear Transforms Distributedly Using Coded Short Dot Products

- Citation key `dutta2017shortdot`.
- Sanghamitra Dutta, Viveck Cadambe and Pulkit Grover.
- [Author manuscript](https://arxiv.org/abs/1704.05181v1), 18 April 2017.
  [Primary text](https://arxiv.org/pdf/1704.05181), Theorem 1,
  Lemmas 1 and 2, Remark 1 and Algorithm 1. Read 27 December 2026.

## Strong comparison

The code expands a linear transform into short rows with prescribed
zeros. An invertible submatrix recovers the answer from sufficiently
many workers. With every worker returning, take m source rows,
m+1 workers and (m+1)r columns. Each worker needs only mr entries.
For this case the relaxed condition in Remark 1 permits appending a
column of ones to an identity matrix with a final zero row. Subtract
the designated source entry from each column, recover it from the
extra row and omit the forced zero. This last specialization is a
deduction from their construction.

## What changes in a matrix unit

Let each short row be one native-weight issue. The preceding
specialization already supplies a solution for a ready block.
It does not price the release time of successive rows, the largest
operand forced by all encoders, or the value of splitting a returning
sum. The [release analysis](../../notes/core/when-one-result-per-issue-delays-a-matrix-product.tex)
uses those distinctions to separate equally efficient static codes
from schedules that remain feasible under arrivals.
