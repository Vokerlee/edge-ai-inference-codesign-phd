# An Algebraic Approach to Network Coding

- Citation key `koetter2003network`.
- Ralf Koetter and Muriel Médard, IEEE/ACM Transactions on Networking, 2003.
- [Author manuscript](https://www.mit.edu/~medard/mpapers/networkcoding.pdf).
- Reviewed 31 December 2026. Focused reading of the assignment argument and proof of Theorem 4.

## One set of coefficients for multiple demands

For multicast the paper combines required nonzero determinants in
one polynomial and chooses coefficients over a sufficiently large
field. Separate solutions per receiver need not specify a common code.

The [consumer-order test](../../notes/core/which-consumer-orders-need-coded-storage.tex)
uses this technique after the prefix capacities determine which cells
must be available at each stage. The support equalities, backing read
budget and state carried after the first deadline need additional
arguments. Existence of a field assignment does not establish a cheap
integer implementation.
