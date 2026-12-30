# RAFT-Stereo: Multilevel Recurrent Field Transforms for Stereo Matching

- Citation key: `lipson2021raftstereo`.
- Lahav Lipson, Zachary Teed and Jia Deng, 2021.
- [Author abstract](https://arxiv.org/abs/2109.07547), [projection](https://github.com/princeton-vl/RAFT-Stereo/blob/6e93ed2169bd858dbb43033988563f3b0bb49506/core/raft_stereo.py#L82-L89) and [update](https://github.com/princeton-vl/RAFT-Stereo/blob/6e93ed2169bd858dbb43033988563f3b0bb49506/core/update.py#L16-L32).
- Focused review on 30 December 2026 of the abstract and pinned
  implementation including the recurrent calls and demo arguments.

The multilevel recurrent graph computes context projections once.
A single three-output convolution per level supplies additive terms
to the update gate, reset gate and candidate. The same context is
read against changing recurrent features. This makes the position
of the sensitive part of each gate unknown at initial storage.
The [joint analysis](../../notes/core/joint-precision-for-a-recurrent-stereo-update.tex)
uses an independent-shift operator domain, which is more permissive
than the implemented trajectories. Caching itself is prior work.
