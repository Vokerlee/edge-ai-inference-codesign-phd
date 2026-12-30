# On the stability properties of Gated Recurrent Units neural networks

- Citation key: `bonassi2020stability`.
- F. Bonassi, M. Farina and R. Scattolini. Preprint, 2020.
- [Primary text](https://arxiv.org/pdf/2011.06806).
  Focused review on 30 December 2026 of Theorem 2.

The authors give a sufficient condition for incremental
input-to-state stability of a gated recurrent unit. This is a
feedback control for comparing two trajectories. The
[reuse proof](../../notes/core/reusing-one-error-through-gated-updates.tex)
holds the other signals fixed across runs and derives a sharp
time-uniform error for that restricted case. A retained bias in
a closed loop also changes the signals driving the next use.
