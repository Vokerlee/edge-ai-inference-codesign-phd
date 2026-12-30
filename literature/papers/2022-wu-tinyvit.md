# TinyViT: Fast Pretraining Distillation for Small Vision Transformers

- Citation key `wu2022tinyvit`.
- Authors: Kan Wu, Jinnian Zhang, Houwen Peng, Mengchen Liu, Bin Xiao, Jianlong Fu and Lu Yuan.
- [Paper](https://arxiv.org/abs/2207.10666v1), [architecture](https://arxiv.org/pdf/2207.10666#page=7).
- Reading on 2026-12-30 covered the model family, attention structure and dimensions, with a separate check of the implementation. Training results were not reproduced.

## Why this graph matters

The paper studies pretraining by distillation for small vision
transformers. TinyViT-11M moves from widths 64 and 128 to 256 and
448. Window attention, local convolutions and residual connections
create several places at which a value projection can be judged.
The [timm implementation](https://github.com/huggingface/pytorch-image-models/blob/v1.0.22/timm/models/tiny_vit.py)
and [frozen weights](https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k/tree/47df2afc2abd1405d5917a6ceabf9b921ca3d5ad)
identify the actual graph used for the numerical comparisons.

The [return test](../../research/applications.md#independent-fields-on-tinyvit)
concerns the 256-wide stage. The [delivery comparison](../../research/applications.md#value-delivery-in-the-final-attention-stage)
uses both 448-wide blocks. Concatenation preserves separate heads,
but a learned projection mixes their outputs. Its coefficients can
change the error ordering of input routes. The integer codes and
pruning interventions are separate research controls. They do
not describe the published training procedure.
