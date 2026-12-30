# On uniqueness and computation of the decomposition of a tensor into multilinear rank-(1,L_r,L_r) terms

- Citation key `domanov2018decomposition`.
- Ignat Domanov and Lieven De Lathauwer.
- [Author manuscript](https://arxiv.org/abs/1808.02423v3), 7 August 2018,
  revised 5 December 2019. [Primary text](https://arxiv.org/pdf/1808.02423),
  Section 1 including (1.1). Definition checked 30 December 2026.

## What the factorization captures

Each term has a vector in one mode and a matrix in the two others.
The matrix has rank L_r. Several products can thus have the same
direction in the first mode. The paper studies uniqueness and computation
of such decompositions.

## Consequence for one matrix issue

Take the first mode to be output positions. With free linear activation
and weight forms, a sum of at most L scalar products returned in one
direction gives exactly a term with matrix rank at most L. Conversely a
rank factorization supplies the forms. This equivalence is our reading
for the machine model. It does not impose a byte alphabet on one set
of forms. [A masked addition](../../notes/core/when-a-channel-mask-costs-one-matrix-issue.tex)
changes the byte cost while preserving both ordinary rank and the
minimum unrestricted block count.
