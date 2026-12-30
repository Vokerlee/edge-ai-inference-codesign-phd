# What can the cooperative coding model certify for an accelerator?

**Series.** [Information](../SERIES.md#information)

**Status.** Analytical separation of error criteria on the same wiring.

**Basis.** [Sefidgaran and Tchamkerten, Definitions 1–2](../../../literature/papers/2015-sefidgaran-cooperative-computation.md),
[Feizi and Médard](../../../literature/papers/2009-feizi-multifunctional-compression.md),
[Zhang, Yang and Guang](../../../literature/papers/2026-zhang-asymmetric-function-compression.md)
and the [finite threshold proof](../../../notes/core/the-price-of-an-unknown-comparison-threshold.tex).

**Limit.** This comparison attributes the model and separates two
criteria. It does not claim priority for a general network coding problem.

## The exact reduction

Let the two local sums be the two sources. Use the private channel
for the internal message and the public channels for the returned
words. If all thresholds remain possible on every input, request the
vector of comparisons for all thresholds. It can be recovered by
calling the late decoder once per threshold on the same two words.
Conversely a decoder for the vector can return any requested coordinate.

Thus the wiring is already present in cooperative function computation.
Requiring several functions of the same observations also has a known
joint distinction test. The additional calculation here fixes a single
use, exact recovery, two separately bounded words and a hidden bit.
For integer partials spanning [−M,M] and thresholds spanning [−h,h],
the smallest common word alphabet with that bit has M+h+1 symbols.
Counting changes within the largest message class gives necessity.
The shared shifted and clipped sum establishes compatibility across
classes. Counting alone does not produce that decoder.

## Same sources, same rates, different answers

Take independent partials in {−2,−1,0,1,2} and the sign test
[a+b ≥ 0]. Assign mass 15/16 to zero
and mass 1/64 at each other value. Allow one bit per source use on
each public link and at most one on the private link.

For exact recovery on every length-n block, the first public message
and the private message together must identify all 5ⁿ first blocks.
For any two distinct blocks, choose a differing coordinate and set
the second input there to the negative of the larger entry. This
changes that comparison. Equal first and private messages would force
equal second messages for this same second block. Only 4ⁿ pairs of
messages are possible. Even arbitrary batching fails at these rates.

For vanishing block error, omit the private message. Encode each block
with at most n/8 nonzero entries by its index and use a spare code for
overflow. The number of retained blocks is at most

    sum_{j ≤ n/8} binomial(n,j) 4^j ≤ 2^{n[H₂(1/8)+1/4]} < 2^n,

where H₂ is binary entropy in bits. For the inequality, under a
Bernoulli(1/8) law every retained binary support has probability at
least 2^{−n H₂(1/8)}. Each support allows at most 4^{n/8} values.
The count of nonzero entries has mean n/16 and variance 15n/256.
Chebyshev's inequality and a union bound give block error at most
30/n for the two sources together. Both criteria use the same full
support. Removing the deadline alone cannot account for the difference.

Giving the second encoder both inputs changes the answer once more.
It can send the exact sign in one bit on every use. This stronger
observation is free in the asymmetric model, costly on a split array.

## Design consequence

Match access, delay and allowed errors before replacing local links
with coding. A rare exact output can still force a wider interface.
The next alternative to test is pooling the fields of several columns
that read the same activation vector. A scalar lower bound cannot
simply be multiplied by the number of columns.
