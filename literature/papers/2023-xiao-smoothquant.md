# SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models

- Citation key: `xiao2023smoothquant`.
- Authors: Guangxuan Xiao, Ji Lin, Mickael Seznec, Hao Wu, Julien Demouth and Song Han.
- Venue: ICML 2023, PMLR 202, pp. 38087–38099.
- Primary evidence: [proceedings](https://proceedings.mlr.press/v202/xiao23c.html) and [paper](https://proceedings.mlr.press/v202/xiao23c/xiao23c.pdf).
- Reviewed 2026-12-30. Focused reading of the introduction and scale migration argument on pp. 3–4 of the PDF. No reproduction.

## The choice made before execution

For a linear operation, divide activation channels by fixed positive
factors and multiply the corresponding weight channels by the same
factors. This preserves the real product before rounding. The choice
of factors trades activation range against weight range. Moving the
inverse factors into an adjacent operator can remove a runtime step.
The [implementation](2024-smoothquant-shared-input-source.md) also
shows which consumers share one preparation.

## What to compare

Keep this prepared transformation available when selecting a numerical
contract. Once the contract instead fixes several exact integer products
indexed by live group ranges, a different question arises. Which products
can use the same prepared coefficient matrices? The offline scaling
identity alone does not count how many variants must be ready or
whether a change to the quantized target avoids them. Distinguish the
fixed channel factors from any runtime choice of quantization step.
