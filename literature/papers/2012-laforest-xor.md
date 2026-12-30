# Multi-Ported Memories for FPGAs via XOR

- Citation key `laforest2012xor`.
- Charles Eric LaForest, Ming G. Liu, Emma Rae Rapati and J. Gregory Steffan.
- [FPGA 2012, author copy](https://www.eecg.toronto.edu/~steffan/papers/laforest_xor_fpga12.pdf).
- Reviewed 30 December 2026. Focused reading of the abstract and the introduction through the comparison with a live value table.

## The same operation can serve different purposes

The design uses replication, banking and XOR on the read path
to implement multi-ported storage. Registering a parity operation
on a memory path is therefore an existing idea.

The [late pair model](../../notes/core/which-addresses-can-replace-activation-storage.tex)
instead fixes the aggregate read width of two stores. A graph of
possible requests determines whether XOR can reduce the capacity of
the fast store. Port count, per-bank depth and the second store's
address constraints remain part of the comparison. The FPGA results
are not timing evidence for this accelerator.
