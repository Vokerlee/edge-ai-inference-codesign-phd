# Sparsity Invariant CNNs

- Citation key `uhrig2017validity`.
- Jonas Uhrig, Nick Schneider, Lukas Schneider, Uwe Franke, Thomas Brox and Andreas Geiger.
- [3DV 2017, author PDF](https://www.cvlibs.net/publications/Uhrig2017THREEDV.pdf).
- Reviewed 30 December 2026. Focused reading of equations (2) and (3) and Figure 2.

## The control input matters

For depth completion a binary observation mask selects valid contributions.
The denominator depends on their count and the output mask records
whether the window has any observation. A missing measurement and a
valid zero can therefore have different effects.

In the [column comparison](../../notes/core/when-one-mask-bit-replaces-a-column-shift.tex)
the count stays at three, so the spatial choice is isolated from changes
in normalization. The integer output scale and delayed mask are separate
design choices. In particular a hardware argument that needs a delayed
mask cannot use this paper as evidence of the delay. If the mask is
already present, use the early-mask program as the baseline.
