# Morphological filtering on hypergraphs

- Citation key: `sebastian2014filtering`
- V. Bino Sebastian, A. Unnikrishnan, Kannan Balakrishnan and P. B. Ramkumar.
- [Preprint](https://arxiv.org/abs/1402.4258), 18 February 2014.
- Reviewed 30 December 2026. Abstract, lattice definitions and the
  [incidence operators in Section 4](https://arxiv.org/pdf/1402.4258).
  Distinct bibliographic record from the [related article](2014-sebastian-hypergraph-morphology.md).
  No equivalence of the two texts or implementation audit is assumed.

## What this supplies

A set of vertices and a set of hyperedges admit maps in both directions
through incidence. Keeping edges wholly inside a vertex set and then
taking their union retains exactly the vertices covered by those edges.
This is the set operation needed at each threshold when users of a
source form a hyperedge.

In [paired projections](../../notes/core/shared-activations-and-the-links-needed-for-paired-projections.tex)
the same construction tests whether labels could be maxima on shared
sources. The numerical guarantee, the separate graph of permitted
pairs and the resulting issue count need additional arguments.
