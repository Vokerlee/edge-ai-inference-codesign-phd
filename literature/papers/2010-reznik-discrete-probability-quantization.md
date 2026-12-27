# Quantization of Discrete Probability Distributions

- Citation key `reznik2010discreteprobability`.
- Yuriy A. Reznik.
- [Author manuscript](https://arxiv.org/abs/1008.3597v1), 21 August 2010.
  [Primary text](https://arxiv.org/pdf/1008.3597), Sections 4.1 and 4.2,
  nearest types and Proposition 2, especially equation (19).
  Focused reading on 27 December 2026.

## Fixed denominator

The type lattice uses nonnegative counts with a prescribed total.
Rounding and redistributing residual units gives a nearest type.
For dimension n and total D at least floor(n/2), the worst
absolute-sum error in the paper corresponds to half that error
in variation distance, namely floor(n²/4)/(nD). At small totals
one must retain only holes that fit the probability simplex.

## Limits of this control

A matrix lane may be capped even if the accumulator can accept
a larger total. Conversely the total may change from one row
to the next. The [bounded row analysis](../../notes/core/how-lane-and-accumulator-limits-control-normalized-products.tex)
gives an elementary proof including the small-total restriction
and compares against the best feasible fixed total. Encoding a
type by an index is distinct from feeding its integer coordinates
directly into the multiplication.
