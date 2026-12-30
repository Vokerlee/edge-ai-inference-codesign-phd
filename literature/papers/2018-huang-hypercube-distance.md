# On subsets of the hypercube with prescribed Hamming distances

- Citation key `huang2018hypercube`.
- Hao Huang, Oleksiy Klurman and Cosmin Pohoata, [preprint v1](https://arxiv.org/pdf/1812.05989v1), 2018.
- Reviewed 31 December 2026. Focused reading of Theorem 1.1 and the even-diameter setting.

Kleitman's theorem bounds the size of a set of binary vectors
whose pair distances are at most twice a radius by the size of
a ball of that radius, provided the diameter limit is strictly
below the dimension. The authors give an algebraic proof and
study other sets of distances.

To price [late mask responses](../../notes/core/an-exact-packet-count-for-late-masked-products.tex)
one must first show why equality of the transmitted record
bounds distances between integer activations. A Gray path
converts the resulting integer diameter into a binary one.
This is a counting argument, with no Gray-code hardware
assumption and no need to separate channels in the encoder.
