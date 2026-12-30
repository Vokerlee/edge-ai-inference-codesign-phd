# DiscQuant: A Quantization Method for Neural Networks Inspired by Discrepancy Theory

- Citation key: `chee2025discquant`.
- Jerry Chee, Arturs Backurs, Rainie Heck, Li Zhang, Janardhan Kulkarni,
  Thomas Rothvoss and Sivakanth Gopi. COLT 2025, PMLR 291, 924–951.
- [Proceedings](https://proceedings.mlr.press/v291/chee25a.html) and
  [author version](https://arxiv.org/pdf/2501.06417).
- Focused check on 30 December 2026 of the abstract and opening formulation.

The paper studies weight rounding on a chosen quantization grid.
Discrepancy is therefore already an established tool in neural quantization.
The [activation replay calculation](../../notes/core/activation-replay-and-matrix-discrepancy.tex)
holds the weights fixed and asks which ties can be resolved after
the fine activation record has already discarded information. Its
worst-case per-row guarantee does not estimate model accuracy.
