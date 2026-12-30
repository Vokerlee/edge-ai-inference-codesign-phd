# HiKonv: Maximizing the Throughput of Quantized Convolution With Novel Bit-wise Management and Computation

- Citation key `chen2022hikonv`.
- Yao Chen, Junhao Pan, Xinheng Liu, Jinjun Xiong and Deming Chen.
- [Author manuscript](https://arxiv.org/abs/2208.00763v2), 2022,
  revised 12 May 2024. [Primary text](https://arxiv.org/pdf/2208.00763),
  input packing, signed values and output splitting, including
  Figures 5 and 6. Read 30 December 2026.

## Result and scope

HiKonv encodes several low-precision values in one wider operand.
Digit positions align convolution contributions in the product.
The representation, spacing of fields and signed corrections
determine which outputs can be recovered by splitting the word.

## Implication for accelerator design

A packed return may carry several independently usable results.
A bound for a single real-linear decoding direction per issue
cannot exclude this route. Check that the input and weight fields
fit, that accumulation preserves them and that the receiver can
extract them. This is a separate comparison from changing the
basis of several requests within an ordinary dot-product interface.
