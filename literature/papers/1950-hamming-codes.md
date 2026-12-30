# Error Detecting and Error Correcting Codes

- Citation key `hamming1950error`.
- Richard W. Hamming, Bell System Technical Journal 29, 147–160, 1950.
- [Publisher](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) · [paper copy](https://zoo.cs.yale.edu/classes/cs323/doc/Hamming.pdf).
- Reviewed 31 December 2026. Focused reading of single-error correction, the checking number and the parity matrix.

Parity checks can identify the changed position. In the maximal
single-error binary construction the nonzero position labels are
all present. Unit labels identify a set of parity coordinates.

The [late product record](../../notes/core/an-exact-packet-count-for-late-masked-products.tex)
uses this geometry for lossy coding. The producer moves the
low plane to a nearby codeword intentionally, then omits its
redundant positions. A separate count controls the effect on
all future subset sums. The channel error correction result
alone does not provide that numerical guarantee.
