# A simple proof of the Moore-Hodgson Algorithm for minimizing the number of late jobs

- Citation key `cheriyan2021late`.
- Joseph Cheriyan, R. Ravi and Martin Skutella, [arXiv:2104.06210](https://arxiv.org/abs/2104.06210), 2021.
- Reviewed 31 December 2026. Focused reading of [the proof](https://arxiv.org/pdf/2104.06210), pp. 1–3, especially Theorem 2 and the first violated prefix.

For independent jobs available at the start on one machine,
order by deadline. When the first late completion appears,
removing a longest job in that prefix is compatible with some
optimum for the number completed on time. This does not price
unequal rewards or arbitrary release times.

## Use for a pair of compute paths

The [correction model](../../notes/core/the-value-of-foresight-when-a-matrix-product-can-be-repaired.tex)
has releases determined by earlier decisions. Applying the
single-machine algorithm directly to measured correction times
misses a lost service opportunity. For fixed panel order and a
single final join, eliminating the overrun and reversing the
order creates one deadline per eligible panel. Its job length
must include one extra tick for the displaced matrix issue.

The classical result supplies the offline selection rule after
this reduction. Finite pending work and hidden future labels
need their own argument. An arbitrary vector schedule competing
with nonlinear operations need not reduce to these deadlines.
