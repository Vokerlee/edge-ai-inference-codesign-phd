# Efficient Spatially Sparse Inference for Conditional GANs and Diffusion Models

- Citation key `li2022sige`.
- Muyang Li, Ji Lin, Chenlin Meng, Stefano Ermon, Song Han and Jun-Yan Zhu.
- [NeurIPS project and code](https://github.com/lmxyy/sige),
  [expanded primary text](https://arxiv.org/html/2211.02048v4).
  Focused reading on 27 December 2026 of the gather and scatter
  description, experimental setup and small-block limitations.

## Actual unit of work

SIGE turns a change mask into active block indices, gathers
overlapping inputs and scatters active results into cached
activations. The authors report a sparse block size of six for
3×3 convolution, two sites of input overlap at unit stride and
FP32 evaluation. Very small blocks can cause poor locality.

## Why edit area is insufficient

A full six-by-six input supplies four-by-four valid outputs.
Even if the active blocks are far apart, the two-by-two output
tiles inside each block have neighbors. This excludes the
[isolation-based comparison](../../research/results.md#mask-isolation)
for unions of such full blocks. This observation concerns a
sufficient bound for another machine. It is not a reproduction
of SIGE throughput or a critique of its sparse inference result.