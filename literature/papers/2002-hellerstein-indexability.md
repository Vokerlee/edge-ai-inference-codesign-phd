# On a Model of Indexability and Its Bounds for Range Queries

- Citation key `hellerstein2002indexability`.
- Joseph M. Hellerstein, Elias Koutsoupias, Daniel P. Miranker, Christos H. Papadimitriou and Vasilis Samoladas, [Journal of the ACM 49(1)](https://doi.org/10.1145/505241.505244), 35–55, 2002.
- Reviewed 31 December 2026. Focused reading of [the primary paper](https://sites.cs.ucsb.edu/~suri/cs231/Rlist/index.pdf), Section 3, especially Definitions 3.5–3.7.

Indexability treats a collection of items and queries as a workload.
A storage design groups items into bounded blocks. A query may
be served by several different covers. Redundancy and the worst
ratio of required blocks to the size-based ideal are separate costs.

## Transfer to a two-part output

The [quantized output problem](../../notes/core/the-price-of-an-extra-late-code-for-quantized-outputs.tex)
uses attainable answers as items. Each value of the information
that can be read again induces one query. A late symbol is a
block name and the earlier message is an offset. With no free
copy of the earlier message at the sender, the number of kept
states is the unnormalized cover size. Redundant blocks cost
additional late codes. This identification depends on who has
each message. It does not impose a search tree or a disk layout.

The covering formulation is an established abstraction. The finite
threshold in the note uses overlap of successive queries. The
joint-channel converse sums incidences using a volume inequality.
The paper is not cited as establishing either particular threshold.
