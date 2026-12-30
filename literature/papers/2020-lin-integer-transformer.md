# Towards Fully 8-bit Integer Inference for the Transformer Model

- Citation key: `lin2020integertransformer`
- Ye Lin, Yanyang Li, Tengbo Liu, Tong Xiao, Tongran Liu and Jingbo Zhu.
- [IJCAI 2020, pp. 3759–3765](https://www.ijcai.org/proceedings/2020/520).
- Reviewed 30 December 2026. [Paper](https://www.ijcai.org/Proceedings/2020/0520.pdf),
  abstract and Section 4.2, including the move from batch to hidden dimension.

The authors replace the standard deviation in layer normalization
by a scaled mean absolute deviation. This removes a square root and
changes what must be summed after centring. Their inference design
includes other changes. The model-level comparison cannot isolate
a storage benefit from this substitution.

The [one-pass analysis](../../notes/core/the-storage-cost-of-a-center-computed-by-the-graph.tex)
uses the two underlying exact reduction functions. Its input cube,
unrounded mean and hidden-state bounds are analytical assumptions
and results of that note. They do not reconstruct an implementation
or compare task quality. A second read or a fused reader can change
which states have to be represented on a device.
