# Mean-payoff Automaton Expressions

- Citation key `chatterjee2010meanpayoff`.
- Krishnendu Chatterjee, Laurent Doyen, Herbert Edelsbrunner, Thomas A. Henzinger and Philippe Rannou, [arXiv:1006.1492](https://arxiv.org/abs/1006.1492), 2010.
- Reviewed 31 December 2026. Focused reading of [the original manuscript](https://arxiv.org/pdf/1006.1492), pp. 6–7, product, Lemma 1 and the following example.

A common letter drives several weighted automata. A transition
in the product carries the vector of their individual weights.
Within a strongly connected product the authors relate the closure
of values from an initial path followed by a repeated cycle to
the convex hull of simple-cycle averages. Componentwise lower
limits of arbitrary infinite sequences need additional care.

## Transfer to processor control

In the [visibility problem](../../notes/core/the-queue-cost-of-intermittent-activation-visibility.tex)
a common letter specifies a table of actions and next states.
One component describes each possible input stream. Independent
per-stream optima give lower bounds on cycle averages. A cycle
simultaneously meeting all those lower bounds can be tested using
the sum of the excess costs. A finite path decomposition suffices.

This comparison gives an established basis for the general
product argument. The queue needed for a prescribed mask of
visible activation sites is a separate calculation involving
integral service steps, timing and the residue of pending work.
