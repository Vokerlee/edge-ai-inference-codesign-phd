# Optimal DNN Primitive Selection with Partitioned Boolean Quadratic Programming

- Citation key: `anderson2018primitives`.
- Andrew Anderson and David Gregg. [Author manuscript](https://arxiv.org/abs/1710.01079v2),
  version 2, 2 November 2018.
- Focused reading of the [paper](https://arxiv.org/pdf/1710.01079):
  abstract, motivation, primitive compatibility and §3.1 on conversion costs.

## What changes a layer choice?

A fast primitive can require an expensive conversion at the next layer.
The authors jointly choose implementations using a vector of unary
costs for each layer and pairwise cost tables for connected layers.
Their conversion model can use intermediate layouts when a direct
conversion is unavailable. The model exposes a cost that a pass repairing
layouts after independent primitive selection can miss.

## Boundary of the comparison

This is a prior use of PBQP to optimize an inference graph. A new
target device or a different solver can change runtime without changing
the formulation. For a tensor with several readers, check whether a
conversion is paid once or once per edge. An additive cost over edges
also needs justification if transfers overlap computation.

[CLADO](2025-deng-clado.md) models a different dependence. Quantization
choices can interact through their effect on the final loss even when
the corresponding layers share no direct data edge. The two kinds of
pairwise costs require different measurements.