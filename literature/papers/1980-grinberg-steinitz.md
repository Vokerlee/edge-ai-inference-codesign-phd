# Value of the Steinitz constant

- Citation key `grinberg1980steinitz`.
- V. S. Grinberg and S. V. Sevast'yanov, [Functional Analysis and Its Applications 14](https://doi.org/10.1007/BF01086559), 125–126, 1980.
- Reviewed 31 December 2026. [Russian original](https://www.mathnet.ru/links/8e440def2c2031f53312b2ea2a5219db/faa1805.pdf), pp. 56–57, statement of the dimension bound.

For vectors of norm at most one with sum zero, a permutation
can keep all prefix sums inside the ball whose radius is the
dimension. The norm is selectable. The theorem does not require
Euclidean length.

## Use for independently advancing groups

In the [grouped matrix problem](../../notes/core/reordering-channel-groups-under-a-fixed-return-budget.tex)
subtract the mean duration across groups from each job. Equal
totals produce zero sum. On the centered subspace take the
difference between largest and smallest components as the norm.
The resulting spread bounds the lead of one group over a slower
group. A separate reservation argument translates that spread
into a depth and handles unequal totals with padding.

The theorem requires freedom to choose the order from the full
input. It does not supply a cost-free raster permutation, a tight
minimum for binary jobs or a bound on the number of bits in a
partial sum.
