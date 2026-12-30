# Fourier Sparsity and Dimension

- Citation key `sanyal2019fourier`.
- Swagato Sanyal, [Theory of Computing 15(11)](https://theoryofcomputing.org/articles/v015a011/), 2019.
- Reviewed 31 December 2026. Focused reading of the abstract and Proposition 2.7 in the [paper](https://theoryofcomputing.org/articles/v015a011/v015a011.pdf).

## The exact Boolean comparison

Proposition 2.7 recalls the characterization, attributed to Gopalan
and coauthors, of the minimum number of fixed parity probes for one
Boolean answer by the dimension of its Fourier support. The paper
bounds that dimension in terms of Fourier sparsity.

The [activation argument](../../notes/core/when-parity-cannot-hide-an-activation-bit.tex)
compares all output diameters at once for a fixed choice of logits
and allows absolute error in real or integer coordinates. The
decoder may be nonlinear. Restricting observations to binary
affine functions is essential. The reader-specific replacement
by raw bits does not solve a shared placement across banked stores.
