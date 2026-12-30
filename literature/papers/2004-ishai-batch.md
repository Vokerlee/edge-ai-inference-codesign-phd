# Batch Codes and Their Applications

- Citation key `ishai2004batch`.
- Yuval Ishai, Eyal Kushilevitz, Rafail Ostrovsky and Amit Sahai.
- [Author copy](https://web.cs.ucla.edu/~rafail/PUBLIC/62.pdf), 2004.
- Reviewed 30 December 2026. Focused reading of the abstract and bucket access model.

## What is the storage variable?

A batch code distributes an encoded collection across buckets so a
specified number of requested entries can be recovered with a bounded
number of probes per bucket. This is the natural baseline for any
claim that independent memory banks enable parallel reads.

The [late pair](../../notes/core/which-addresses-can-replace-activation-storage.tex)
keeps the original activations at fixed addresses, charges a separate
fast record and restricts the allowed pairs by a graph. Allowing
the backing rows to be recoded changes the placement problem. The
read budget and where redundancy is allowed must be matched before
comparing storage numbers.
