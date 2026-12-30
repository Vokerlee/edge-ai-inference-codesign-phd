# The Wordlength Determination Problem of Linear Time Invariant Systems with Multiple Outputs — A Geometric Programming Approach

- Citation key `chan2006wordlengths`
- S. C. Chan and K. M. Tsui, ISCAS 2006
- [Primary text](https://hub.hku.hk/bitstream/10722/45920/1/129140.pdf) · [DOI](https://doi.org/10.1109/ISCAS.2006.1693807)
- Focused review on 2026-12-30 of the model in Sections III and IV, with the introduction. No numerical reproduction.

## The relevant comparison

Multiple output constraints can already drive the allocation of internal
word lengths. Chan and Tsui relax discrete bit widths and use geometric
programming. They also consider incremental integer allocation. The
noise calculation propagates variances under a decorrelation assumption.

For a shared buffer with several possible future readers, ask a different
question. Can a more complicated description save even one stored bit
while preserving each reader's maximum error on a finite input set?
A continuous optimum alone cannot answer it. A useful comparison must
identify the simultaneous input variations, the packet boundaries and
the way a non-power-of-two alphabet is paid for.

[Independent packet criterion](../../research/results.md#when-a-common-reconstruction-costs-an-extra-bit) ·
[Functional scalar quantization](2011-misra-functional-scalar-quantization.md)
