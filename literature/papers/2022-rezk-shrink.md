# Shrink and Eliminate: A Study of Post-Training Quantization and Repeated Operations Elimination in RNN Models

- Citation key: `rezk2022shrink`.
- Nesma M. Rezk, Tomas Nordström and Zain Ul-Abdin.
  Information 13(4), 176, 2022.
- [Publisher text](https://www.mdpi.com/2078-2489/13/4/176).
  Focused review on 30 December 2026 of the abstract and introduction.

Post-training quantization and differences between consecutive
activation vectors can be used together to skip repeated work
in recurrent networks. This is a relevant alternative when the
dynamic input varies slowly. The [stereo analysis](../../notes/core/joint-precision-for-a-recurrent-stereo-update.tex)
instead concerns the error from a context contribution reused
exactly while another contribution changes. A one-update bound
does not estimate the savings from skipping operations over time.
