# LLVM register allocation with PBQP

- Citation key: `llvm2025pbqp`.
- LLVM Project, release tag `llvmorg-20.1.8`.
- Source inspection of [allocator selection](https://github.com/llvm/llvm-project/blob/llvmorg-20.1.8/llvm/lib/CodeGen/TargetPassConfig.cpp#L1363-L1389),
  [costs and allocation rounds](https://github.com/llvm/llvm-project/blob/llvmorg-20.1.8/llvm/lib/CodeGen/RegAllocPBQP.cpp#L398-L486),
  [the solve loop](https://github.com/llvm/llvm-project/blob/llvmorg-20.1.8/llvm/lib/CodeGen/RegAllocPBQP.cpp#L849-L879),
  [ordering](https://github.com/llvm/llvm-project/blob/llvmorg-20.1.8/llvm/include/llvm/CodeGen/RegAllocPBQP.h#L410-L499)
  and [reduction rules](https://github.com/llvm/llvm-project/blob/llvmorg-20.1.8/llvm/include/llvm/CodeGen/PBQP/ReductionRules.h#L74-L213).
  No compiler runs.

## What is the objective?

A virtual register can be assigned a physical one or spilled.
Conflicting assignments can carry infinite cost. Coalescing preferences
can also change the costs when enabled. The solver prioritizes degree
zero, one and two reductions, then uses allocation-specific heuristics.
A remaining register option guarantees feasibility at that node but
does not ensure the cheapest assignment of its neighbors.

## What can a comparison establish?

The generic optimized path selects Greedy by default, subject to target
and user overrides. PBQP is an alternative. An isolated PBQP solve
measures one stage of one allocation round. Spilling can introduce
new live intervals and require another round. Report objective value,
solver time, total compilation time and execution of the emitted code
separately. Compare the same instance and check all constraints before
comparing scores. [Primitive selection](2018-anderson-primitive-selection.md)
uses the same mathematical form with a different objective.