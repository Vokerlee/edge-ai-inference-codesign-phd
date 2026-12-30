# Coded convolution for parallel and distributed computing within a deadline

- Citation key `dutta2017codedconvolution`.
- Sanghamitra Dutta, Viveck Cadambe and Pulkit Grover.
- [Author manuscript](https://arxiv.org/abs/1705.03875v1), 10 May 2017.
  [Primary text](https://arxiv.org/pdf/1705.03875), Section V and
  the stated deadline objective. Read 30 December 2026.

## Result and scope

The authors partition long signals and linearly encode segments.
A sufficient subset of returned sub-convolutions permits recovery
despite slow workers. The paper compares the risk of missing a
deadline with replication under specified computation time models.

## Implication for accelerator design

The useful control is coding along the request dimension. Applying
one fixed nonzero combination to two unrestricted rows of length
3C leaves all 3C coordinates potentially nonzero. A unit accepting
2C terms needs additional structure. This deduction concerns that
particular whole-row adaptation. [Short-Dot](2017-dutta-short-dot.md)
provides the stronger control by forcing zeros at chosen coordinates.
