# Wavelet Diffusion Models Are Fast and Scalable Image Generators

- Citation key: `phung2023wavediff`.
- Authors: Hao Phung, Quan Dao and Anh Tran.
- Publication: CVPR 2023.
- Sources: [paper, Figures 3 and 4](https://arxiv.org/html/2211.16152v2), [authors' implementation](https://github.com/VinAIResearch/WaveDiff/tree/f1ad48bbc7a8bb95fc90f87e7811ac2513a4411e).
- Reviewed: 2026-12-30. Focused reading of generator structure and frequency-aware blocks. Source inspection at the revision above. No model execution.

## What must survive until the upsampling block?

The generator separates coarse and detail components at several resolutions.
With the frequency branch enabled the [downsampling path](https://github.com/VinAIResearch/WaveDiff/blob/f1ad48bbc7a8bb95fc90f87e7811ac2513a4411e/score_sde/models/layerspp.py#L400-L405)
sends the coarse feature onward and returns three detail planes.
The [producer](https://github.com/VinAIResearch/WaveDiff/blob/f1ad48bbc7a8bb95fc90f87e7811ac2513a4411e/score_sde/models/ncsnpp_generator_adagn.py#L774-L779)
pushes the triple onto a stack. The [matching consumer](https://github.com/VinAIResearch/WaveDiff/blob/f1ad48bbc7a8bb95fc90f87e7811ac2513a4411e/score_sde/models/ncsnpp_generator_adagn.py#L874-L878)
pops it. The [upsampling block](https://github.com/VinAIResearch/WaveDiff/blob/f1ad48bbc7a8bb95fc90f87e7811ac2513a4411e/score_sde/models/layerspp.py#L378-L398)
concatenates the three planes in band order, scales them by one half,
uses a three-group 3 by 3 convolution, and doubles its output before
two inverse transforms. The [convolution helper](https://github.com/VinAIResearch/WaveDiff/blob/f1ad48bbc7a8bb95fc90f87e7811ac2513a4411e/score_sde/models/layers.py#L132-L138)
passes the group count to PyTorch. Hence each convolution row sees
one detail band across channels and neighboring sites. The three
groups may have different filters.

## Boundary for a storage comparison

A detail record can be priced separately only after the coarse path
has consumed or retained what it needs. Keep the low branch and any
other skips unchanged. The residual shortcut that mixes four bands
does not satisfy the same condition. The [WCC comparison](2022-finder-wavelet-compression.md)
instead selects spatial coefficients for pointwise computation.
A finite byte input, a bound on the error at the grouped convolution
and a proposed packed format would be additional assumptions.
The paper does not measure such a packet or its effect on generation.
