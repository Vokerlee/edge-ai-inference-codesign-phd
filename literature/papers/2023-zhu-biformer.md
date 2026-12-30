# BiFormer — Vision Transformer with Bi-Level Routing Attention

- Citation key `zhu2023biformer`.
- Lei Zhu, Xinjiang Wang, Zhanghan Ke, Wayne Zhang and Rynson Lau.
- [CVPR 2023, primary paper](https://openaccess.thecvf.com/content/CVPR2023/papers/Zhu_BiFormer_Vision_Transformer_With_Bi-Level_Routing_Attention_CVPR_2023_paper.pdf).
- Reviewed 31 December 2026. Routing, gather pseudocode and token attention, checked against revision `1697bbbeafb8680524898f1dcaac10defd0604be`.

## Where the read decision is made

The [NCHW operator](https://github.com/rayleizhu/BiFormer/blob/1697bbbeafb8680524898f1dcaac10defd0604be/ops/bra_nchw.py#L61-L92)
forms query, key and value tensors together. Regional means of the
queries and keys determine a list shared by the heads. The
[receiver](https://github.com/rayleizhu/BiFormer/blob/1697bbbeafb8680524898f1dcaac10defd0604be/ops/torch/rrsda.py#L90-L112)
gathers keys and values before the two matrix products and the
intervening softmax. Thus the same indices can address both fields.
If a design waits for the fine scores, the value addresses have
more information than at the routing step.

The [stage settings](https://github.com/rayleizhu/BiFormer/blob/1697bbbeafb8680524898f1dcaac10defd0604be/models/biformer_stl_nchw.py#L217-L229)
give a useful geometry for the [bank test](../../notes/core/when-routed-attention-needs-split-addresses.tex).
For a 224-pixel square and the third stage the selected grid contains
sixteen regions out of 49. The value-only service phase, discrete
codes, port widths, independent inputs and alternative address choices
belong to the test. The source does not establish a trained four-bit
deployment or separate physical storage of the two gathered fields.
