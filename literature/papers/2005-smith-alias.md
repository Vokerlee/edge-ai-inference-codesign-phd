# An Analysis of the Alias Method for Discrete Random-Variate Generation

- Citation key `smith2005alias`.
- J. Cole Smith and Sheldon H. Jacobson, [INFORMS Journal on Computing 17](https://doi.org/10.1287/ijoc.1030.0063), 321–327, 2005.
- Reviewed 31 December 2026. [Article](https://www2.stat.duke.edu/courses/Spring06/sta293.2/alias.pdf), pp. 321–322.

The alias method represents a distribution using equal bins
with at most two outcomes in each bin. The paper studies the
cost of sampling given freedom to design this table. Optimizing
the table is a different problem from producing one valid table.

## Use for pooled issue

In [the issue problem](../../notes/core/the-slot-cost-of-ordered-and-bypass-digit-issue.tex)
a bin holds the work of one tick. Outcomes become destinations,
and weights are integer task counts. Two labels in a bin need
not imply two live partial sums across the entire schedule.
Keeping the unfinished contributor in the next pair supplies
that invariant. An ordered output has a different slot bound.
The scheduling conclusions are derived in the note.
