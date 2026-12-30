# On Coresets for Clustering in Small Dimensional Euclidean spaces

- Citation key: `huang2023smallcoresets`.
- Lingxiao Huang, Ruiyuan Huang, Zengfeng Huang and Xuan Wu, ICML 2023.
- Reviewed 30 December 2026. [Paper](https://proceedings.mlr.press/v202/huang23h/huang23h.pdf),
  introduction, one-dimensional bounds and technical overview in
  Sections 1.2–1.3. The full proof and implementation were not checked.

For one centre on the line, a weighted summary can approximate the
sum of distances over possible queries. The authors report an inverse
square root dependence on the relative tolerance up to logarithmic
factors. Moving the centre away from the optimum increases the
permissible absolute error. Replacing a bucket by its weighted mean
preserves the cost if the centre is outside the bucket.

The [normalization comparison](../../notes/core/how-a-decision-margin-prices-one-pass-normalization.tex)
uses those observations as a baseline. The network supplies only
its own mean and returns one decision bit. A lower bound on weighted
set size for an arbitrary query does not give a bit lower bound
for that reader and general coding.
