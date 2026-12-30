# Swin2SR: SwinV2 Transformer for Compressed Image Super-Resolution and Restoration

- Citation key `conde2022swin2sr`.
- Authors: Marcos V. Conde, Ui-Jin Choi, Maxime Burchi and Radu Timofte.
- [Paper](https://arxiv.org/abs/2209.11345v1), [authors' project](https://github.com/mv-lab/swin2sr).
- Reading on 2026-12-30 covered the abstract, implementation and model metadata. The study here does not reproduce the paper's image metrics.

## Why this graph matters

The paper studies image restoration with SwinV2, including classical
super-resolution and reconstruction from compressed inputs. The
[classical ×2 configuration](https://huggingface.co/caidas/swin2SR-classical-sr-x2-64/blob/cee1c923c6a37361c6e5650b65dcf4be821e5d52/config.json)
uses pixel shuffle. The [implementation](https://github.com/huggingface/transformers/blob/v4.57.1/src/transformers/models/swin2sr/modeling_swin2sr.py)
forms 64 intermediate features and projects them to four spatial
phases per feature. The final image convolution follows their
permutation. The [checkpoint](https://huggingface.co/caidas/swin2SR-classical-sr-x2-64/tree/cee1c923c6a37361c6e5650b65dcf4be821e5d52)
identifies the trained weights.

The [operator comparison](../../research/applications.md#two-panels-before-pixel-shuffle)
uses these phases to test which readers can share an activation
broadcast. Preserving every phase is a sufficient internal contract.
The final image need not distinguish every change to a phase.
The integer alphabet and broadcast budget belong to the comparison.
