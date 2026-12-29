# Publications

[Lookahead for kernel selection](layout-lookahead/README.md) contains the English paper, proof and experiment links.

[PaVT 2027 · Parallel PBQP solving](pavt-pbqp/README.md) contains the English manuscript, application evidence and release checks.

[Reproduce both graph studies](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/9f18f025ecc3491ff9877c4445492e18af1d2dbd/reports/guide/graph-studies.md)
from the archived kernel profiles, filter graphs and inference records.
The guide groups the studies by question, including negative results.
Use a paper's verification archive to check its claims offline. For a fresh
measurement, use the corresponding capture procedure and external inputs.

Manuscript sources are kept in one directory per article. The current
`gemm-simulator-accuracy` manuscript is the existing Russian article draft.

The separate [history-of-science report](history-of-science/README.md) covers
the development of energy-efficient neural-network computing, including
research from the 1930s–1990s. Its Russian text, bibliography and MIPT title page
are maintained in LaTeX independently of the article.

Requires GNU Make, `latexmk`, and the engines and packages documented in each
publication's README. The GEMM article uses pdfLaTeX and BibTeX, including
Russian language/T2A fonts and TikZ; the history report uses XeLaTeX and
Times New Roman, with TeX Gyre Termes as a fallback.
The publications Makefile builds all articles; each article also has its own Makefile.
Generated PDFs are written directly to this directory, named after the article
(for example, `gemm-simulator-accuracy.pdf`). Auxiliary files stay in each
article's ignored `build/` directory. Generated PDFs are also ignored by Git.
The `clean` target removes generated files. Builds retain their PDF and log,
and run with shell escape disabled. `latexmk` invokes the selected compiler and
handles any additional passes needed for references and bibliographies.

The [GEMM article README](gemm-simulator-accuracy/README.md) documents its editable
Word export, journal formatting evidence and optional DOCX-derived PDF preview.
Generated Word files also appear directly here and remain ignored by Git.

The repository-local [formal LaTeX writing skill](.agents/skills/formal-latex-writing/SKILL.md)
guides scientific prose, notation, quantitative comparisons and the distinction
between observed results, mathematical conclusions and hypotheses. Its local
context is confined to `publications`; it requires no global skill installation.
