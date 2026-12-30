# See More Than Once — Kernel-Sharing Atrous Convolution for Semantic Segmentation

- Citation key: `huang2019ksac`
- Ye Huang, Qingqing Wang, Wenjing Jia and Xiangjian He.
- [Preprint, version 4](https://arxiv.org/abs/1908.09443v4), 16 November 2019.
- Reviewed 30 December 2026. [Manuscript](https://arxiv.org/pdf/1908.09443),
  Figures 2 and 4, Algorithm 1, data preparation and Sections 5.3–5.4.
  The study below does not reproduce the reported segmentation experiments.

## Geometry that can be used as evidence

The same spatial kernel operates at multiple dilations on a common
input. For one configuration a three-by-three filter serves rates
6, 12 and 18 before branch normalization. The input seen by one
coefficient can be identical across branches even when the output
locations differ. A change to the rate set or output stride affects
which positions can be assigned without padding.

The [finite map comparison](../../notes/core/when-a-whole-layer-beats-the-projection-grid.tex)
uses that graph to test a complete-group design against an aligned
tap control. The map extents, quantization rules, product count and
two-destination interface are independent study choices. In particular
a crop size and encoder stride alone do not specify all intermediate
shapes, and the reported model quality does not validate these choices.
