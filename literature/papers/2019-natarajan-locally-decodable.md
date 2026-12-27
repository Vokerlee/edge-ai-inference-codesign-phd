# Locally Decodable Index Codes

- Citation key: `natarajan2019local`.
- Lakshmi Natarajan, Prasad Krishnan, V. Lalitha and Hoang Dau,
  2019 preprint.
- [Primary text](https://arxiv.org/pdf/1910.08745), abstract and
  Section IV-B, in particular the scalar construction and time sharing,
  read 27 December 2026.

## Strong comparison

The paper studies the number of codeword symbols a receiver
queries per demanded symbol. For the directed cycle the scalar
code at rate N − 1 has two receivers reading one symbol each
and the rest reading two. Time sharing equalizes the load.
The total of 2(N − 1) is a direct control when one projection
code dimension is missing.

## Boundary

The directed cycle has specified message side information.
A matrix program chooses the set of ready coordinates to omit
for each possible reply. Its remaining work has a hard lane
budget and a fixed signed range. Coincidence of read counts
in the single-deficit case does not imply identical feasible
programs in either direction.
