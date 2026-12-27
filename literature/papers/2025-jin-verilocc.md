# VeriLocc: End-to-End Cross-Architecture Register Allocation via LLM

- Citation key: `jin2025verilocc`.
- Lesheng Jin, Zhenyuan Ruan, Haohui Mai and Jingbo Shang. EMNLP 2025.
  [Proceedings](https://aclanthology.org/2025.emnlp-main.1538/).
  Scope: abstract and named evaluation workloads.

The authors generate target-specific register assignments and use
verification to guide regeneration for GPU matrix multiplication and
attention kernels. This motivates separate reporting of feasibility,
optimization score and generated-code performance. A valid assignment
on the first attempt and eventual success after retries have different
costs. Neither is evidence that a PBQP solver improves compilation time.