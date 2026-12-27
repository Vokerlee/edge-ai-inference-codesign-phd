# Winograd Convolution for Deep Neural Networks: Efficient Point Selection

- Citation key `alam2022efficientpoints`.
- Syed Asad Alam, Andrew Anderson, Barbara Barabasz and David Gregg.
- [Author manuscript](https://arxiv.org/abs/2201.10369), January 2022.
  Focused reading of the [primary text](https://arxiv.org/pdf/2201.10369),
  abstract and point-selection motivation, 27 December 2026.

## Which freedom does the compiler already have?

The interpolation points need not be small integers. Groups related
by sign and reciprocal can cause cancellation in the transforms.
The authors use the dependence of floating-point error on a real
parameter to guide the choice of points.

## Comparison

A comparison against only one standard grid is insufficient.
For the [trained operand question](../../research/results.md#dense-filtering-widths)
the target is exact recovery of the original integer operator.
Even after granting a scale for each plane and output, the weight
bytes and the shared integer activation map restrict which rational
directions can coexist. This differs from optimizing the numerical
error of an approximate transform.