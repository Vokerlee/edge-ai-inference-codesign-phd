# Maximum Matching and a Polyhedron With 0,1-Vertices

- Citation key: `edmonds1965maximum`
- Jack Edmonds, Journal of Research of the National Bureau of Standards,
  Section B, 69B, 125–130, 1965.
- Reviewed 30 December 2026. [Original paper](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf),
  pp. 125–126, matching constraints and odd sets.

A matching uses each vertex at most once. Within any odd subset it
can contain at most half the subset size rounded down. The extra
constraints matter even in a triangle, where assigning one half to
each edge meets the vertex bounds but exceeds one internal pair.

In the [return pricing proof](../../notes/core/pricing-recomputation-and-live-returns-in-a-shared-convolution.tex),
three branches at a site give exactly this triangle. A nonnegative
price for it and prices for individual requests suffice to bound
weighted savings. We need only the validity of these inequalities.
The matching theorem alone does not enforce storage across visits
or guarantee a realizable hardware order.
