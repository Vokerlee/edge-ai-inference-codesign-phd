# Medians and Beyond — New Aggregation Techniques for Sensor Networks

- Citation key: `shrivastava2004qdigest`.
- Nisheeth Shrivastava, Chiranjeeb Buragohain, Divyakant Agrawal and
  Subhash Suri, SenSys 2004.
- Reviewed 30 December 2026. [Paper](https://courses.csail.mit.edu/6.885/spring06/papers/ShrivastavaBAS.pdf),
  q-digest introduction and Section 3.1, including the two count rules.
  No experimental or distributed claims were checked.

The summary organizes frequencies over a binary tree of value
intervals. A local count condition involving a node, its parent
and its sibling controls when retaining finer detail is justified.

The [gate algorithm](../../notes/core/how-a-decision-margin-prices-one-pass-normalization.tex)
also pools information up a dyadic tree. It preserves sums as
well as counts and tests the parent width times the combined mass
against a changing deviation budget. Its estimate of distance to
a mean and its storage proof require a separate calculation.
