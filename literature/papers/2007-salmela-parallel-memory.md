# Efficient Parallel Memory Organization for Turbo Decoders

- Citation key `salmela2007parallel`.
- Perttu Salmela, Ruirui Gu, Shuvra S. Bhattacharyya and Jarmo Takala, [EUSIPCO 2007](https://www.eurasip.org/Proceedings/Eusipco/Eusipco2007/Papers/b1l-g01.pdf), pp. 831–835.
- Reviewed 31 December 2026. Focused reading of the two-pattern assignment argument.

The sequential and interleaved pairs each form a matching.
Alternating between these pairings rules out odd cycles in the
conflict graph. A static assignment to two banks can therefore
serve both patterns. This distinguishes a bank lower bound from a
conflict due to a particular address function.

In a [state update](../../notes/core/when-a-bank-assignment-needs-the-next-update.tex)
three distinct pairs can form a triangle. The same conflict
argument then rules out fixed placement. Allowing a different
location at the next writeback changes the vertices from names to
versions. A compiler must also check which future events it knows
and what it costs to route the new values.
