# Kernel Dispatch for Neural Network Inference with Limited Precision Lookahead

**Roman Glaz** · Working manuscript.

[Abstract](submission-en.txt) · [Manuscript](article.tex) ·
[Decision theorem](parts/decisions.tex) · [Implementation](parts/compiler.tex) ·
[Evaluation](parts/experiments.tex) · [Message theorem](parts/advice.tex) · [Supplement](sensitivity.tex)

A runtime selects a kernel before the next block can inspect its input.
With two possible layouts at each boundary, we can identify the first
point at which a decision matches the offline optimum. If the application
can decline a request for lower precision, we can instead revise a fixed
schedule and bound its cost even when a change affects later requests.
Both guarantees concern an additive price table.

[**Apply it to a new chain**](#choose-the-dispatch-contract) · [One change or several](parts/experiments.tex) · [Derivations and deployment controls](parts/vetoes.tex)

| Result | Interpretation | Verification |
| --- | --- | --- |
| [Four classifiers](parts/transfer.tex) | ConvNeXt needed up to four requests. BF16 increased the cost of missing information in ResMLP without increasing the minimum preview. On MobileNetV2, skipping 1,100 tests improved latency over testing every block, yet FP32 remained faster. | [Profiles, all paths and paired measurements, check 64](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e5c825bea8ccf37278ecda74b6e7a461423b7722/reports/statistics/2026-12-28-layout-dispatch/transfer) |
| [Optional changes](#choose-the-dispatch-contract) | One extra test covered every eligible stream for the protected 24-profile example. On 5,000 images 16 top predictions changed with no net change in correct answers. | Analyze the votes and validate predictions separately, checks 54 and 57–59 |
| [Stability of one change](parts/vetoes.tex) | Across 24 profiles the cost ordering of the fixed paths survived independent price errors of 5%. Across three captures on the same 1,369 images the median paired speedup ranged from 1.023 to 1.052. | [Price margins and repeated executions, check 63](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e5c825bea8ccf37278ecda74b6e7a461423b7722/reports/statistics/2026-12-28-layout-dispatch/labeled/policies/README.md#stability-of-the-price-comparison-and-repeated-execution) |
| [Keeping earlier layouts](parts/vetoes.tex) | Allowing 4,074 ns above the new optimum raised coverage from 1,024 to 2,560 of 4,096 streams while keeping the fixed price as an upper bound. | Compare total runtime, decisions and predictions across hosts, checks 60–62 |
| [Immediate execution](#immediate-execution) | Optimize the precision sets when the next activation is unavailable. Within-block dependencies support over 72 times as many plans as independent flags. | Two optimality checks, 200 paired executions and all blockwise price combinations |
| [Release times](#release-times) | Future prices and future requests carry different information. In 32 captures a single extra price table recovers the earliest release times, while some decisions still need three future requests. | Exact prefix counts and local certificates |
| [Initial messages](#initial-messages) | The minimum number of messages equals the largest pairwise conflicting set. Allowing nonzero loss changes the criterion. | Conflict witnesses, policies and physical replay |
| [Joint transmission](#joint-transmission) | At 37 bits and three subsequent bits per block, two profiles need initial reads of six and seven bits. The sender needs three future requests. | Matching lower bounds and encoder tables |
| [Executable coverage](#executable-coverage) | 1,764 complete runs cover all 5,440 reachable entries across eight tables. | Minimum flows and replay against offline plans |

The first three rows cover the live application. The supplement also
analyzes preview, message size and verification for externally given
requests. The count over all words is separate from the benchmark on seeded words.
The native dispatcher timings exclude neural computation. The full model
replay measures execution of selected routes, including conversions.

## Cost of limited preview

A plateau is insufficient evidence to stop expanding the window. The
[construction](parts/decisions.tex) realizes every nonincreasing integer
loss sequence ending in zero. The [finite-price proof and window choice](parts/regret.tex)
show how to compare all larger windows when preview has a specified cost.
In the second binary ConvNeXt profile, two and three future requests both
leave 15,099 ns of worst excess while four remove it.
The [exhaustive control](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/72648b89c7da8237dd73b678606281bc48cd1ee1/tests/test_layout_transfer.py)
covers 126 small sequences separately from the inference records.

## Choose the dispatch contract

| What is known at the next block | Decision | Check |
| --- | --- | --- |
| The requested precision is mandatory | Find the earliest safe release of the kernel. A conflicting pair of completions proves that preview is necessary. | [Decision theorem](parts/decisions.tex) |
| The application can veto INT8 and both programs see the same votes | Find the earliest opportunity to extend a fixed mask while preserving the profiled price. | [Replacement test](parts/changes.tex), checks 50 and 51 |
| The application computes votes on live tensors | Compare against the cheapest possible reference continuation once masks differ. If no change is admitted, retain the original table. | [Feedback proof](parts/vetoes.tex), checks 52 and 53 |
| An optional change affects a sensitive block | Clear the vote only if the fixed schedule already requires FP32 there. Recheck predictions on separate images. | [Integration and measurements](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/labeled/policies), check 54 |
| Optional tests are costly, including tests between commitments | Compile the maximum coverage under a cap and measure observation separately from the work it enables. | [One-test derivation](parts/vetoes.tex), checks 57–59 |
| The current path must keep its earlier kernels | Check the cost of the new suffix against both the old schedule and the informed optimum for the new requests. | [Measured thresholds](parts/vetoes.tex), checks 60–62 |

**For a new chain** follow [the table input and runtime guide](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/layout-apply.md).
Begin with the greedy check (55). Include the cost of collecting prices
and warming up the kernels (56). The two-block input below needs no model.

**Try the last two commands first for custom prices.** Run each from
the extracted verification directory with Python 3.12. The first three
use the archived network. No model weights or machine learning framework
are required.

    python -B -S scripts/layout_deploy.py --votes 100001111000
    python -B -S scripts/layout_feedback_table.py --output guarded.bin
    python -B -S scripts/layout_feedback_table.py --mode mixed
    python -B -S scripts/layout_apply.py docs/layout-prices.json --profile demo --votes 10 --output policy.bin
    python -B -S scripts/layout_switch_table.py docs/layout-switch.json --profile demo --mask 1 --allowance 3 --votes 01

The second command writes a six-byte record for each reachable state.
The third demonstrates a case where the stricter comparison leaves no
room for a mixed change. The [executable example](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/scripts/layout_feedback_table.py)
and [operator prices](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/recovery#try-two-blocks)
illustrate the checks. The fourth command builds a dispatcher from a small custom price file.
In the last example the prices for keeping the schedule, changing it and
using full preview are 6, 4 and 1. Reduce the allowance from 3 to 2 and
the program keeps the original schedule. The controller does not predict
classification quality. Compare the revised model with the fixed
one on held-out inputs with the same label map.

**After moving to another host** compare the programs on the same votes,
log the masks and kernel IDs actually executed, then compare predictions.
In the two 1,369-image runs with continued changes, 19 of 20 prediction
differences occurred on identical paths. A path match does not establish
numerical equivalence.

## Review archive

[Build the author review archive](../../.github/workflows/review-packets.yml) · [Run workflow](https://github.com/Vokerlee/edge-ai-inference-codesign-phd/actions/workflows/review-packets.yml)

Select the manuscript revision in GitHub Actions. The workflow reads
the experimental commit from the bibliography, replays its checks and
rebuilds the paper and supplement from isolated source archives.
Download `layout-lookahead-review` and extract the inner ZIP. This copy includes
interactive examples and verification records for author review. Send
only the files required by the chosen venue.

**Quick check.** From the directory containing `comparison.csv`, run
`python reproduce_table.py` with Python 3.12. This reads the bundled
measurements without installing dependencies or running a model.
Use `python reproduce_table.py --pairs > pairs.csv` for the individual
observations. The two opening pages of the supplement map each main
result to its evidence and numbered check.

Run `python reproduce_table.py --by-vote` to recreate `vote-groups.csv`.
It separates skipped tests from vetoes on the 1,369 images in the
[single-change comparison](parts/vetoes.tex). The last two columns count
measured slowdowns. The middle columns give differences in profiled cost.

To audit the four-network study, extract the verification kit and run
`python verify.py 64`. It reprices the recorded paths, checks
optimality after every possible activation band and compares the
per-image latency ratios with the archived summary. The full-network
controls compare observation, execution and numerical quality separately.
To check timing sensitivity without running any networks, download the
[standalone repeat audit](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/24e4414d09ca0ea06654c31aa28aeae9e270824a/scripts/layout_repeat_check.py)
and run `python3 -B -S layout_repeat_check.py reports/statistics/2026-12-28-layout-dispatch/transfer`
from the extracted verification kit. It reads the same saved times as
check 64. Each selection range covers all ways of retaining one measured
time per method and image on that host.

For the BF16 feedback test in the supplement, check 64 compares
the same two compiled tables first with shared activation bands and
then with separate bands after the first differing kernel. The
`bands/replay.json` record contains the bounds under both price
captures and the image and threshold for the largest reversal.
On DeiT, using the original bands would predict a saving for that
image. Recomputing the bands during inference reversed its sign.

For Table 2, `bands.<network>.graded` in the archived `summary.json`
gives the paired ratio against FP32 and `graded_vs_partial` gives the
ratio against the same INT8 thresholds without BF16. For the ConvNeXt
example compare block 14 kernels 0 and 3, then block 15 kernel 0 with
the two different incoming layouts in `binary/convnext.json`.

**Full check.** Extract `verification/layout-verification.zip` separately.
In the extracted directory, run `python verify.py --list` to select a
check or `python verify.py` to verify every stored result in the kit.
The interactive HTML examples are under `demos/` in the outer directory.

## Release times

[Access to future prices](parts/horizon.tex) · [Decision test and profile counts](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/backlog/prices.md)

Check 33 verifies the one-table horizon for every prefix in all
32 captures. Later prices can vary. Changing the observed prefix or
the next table requires a fresh check.

[Blockwise price changes](parts/visibility.tex) · [Thresholds and examples](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/backlog/mixtures.md)

Check 34 verifies the minimum access to future tables in 18 families
of price combinations. In one two-thread example, only the fifth
table changes. The first four requests remain identical, yet the
fourth decision changes from immediate release to a mandatory wait.

[Choose a layout before revealing a flag](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/layout-flag.html) · [Verification archive](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/docs/verification-archives.md)

[First launch thresholds](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch#when-to-launch-the-first-kernel) ·
[Stream requests and inspect the first incompatible pair](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch#when-does-a-small-number-of-precision-changes-force-a-wait).
Only Python is needed for this replay. The change budget counts
individual product precisions and is distinct from lookahead in blocks.

The [queue census](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch#how-much-work-can-remain-in-the-queue)
counts the delay without storing observed masks. In ResMLP 2 B, 28 of
37 words within one precision change of all FP32 still require delay
three. All 37 words around all INT8 permit immediate decisions. These
are counts of admissible words, not observed traffic.

[Find the exact lead required for each precision flag](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advance)
when the controller can publish flags separately. The one-thread B
example needs only the block 5 token-mixing flag at block 4.
[Execute both paths](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advance/execution). On the two witness words the fourth kernel changes between 18 and 22.

[Shared release barriers](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/calendar)
change which flags are necessary. Under separated releases the last
two blocks suffice to derive exact completion loss for the measured
profiles. The linked report derives a deadline recursion for arbitrary
release calendars and finite word sets.

[Compile and verify the streaming kernel dispatcher](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/controllers)
for any fixed interpolation of the two captures. This record includes
the live input command, the byte format and the scope of the guarantee.

## Immediate execution

[FP32 fallback](parts/return.tex) · [Conditional requests](parts/recovery.tex)

[Recurrence and verification](parts/synthesis.tex) · [Measured controller](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/immediate/README.md)

Check 36 considers fixed flags. Checks 37 and 38 bound the number of
plans by distinct recurrences. Check 39 reprices activation-dependent
requests after inference. Check 40 allows every block to select its
own current table. The optimum counts choices within the permitted
sets. The new interface excludes the all-FP32 plan. It makes no
prediction of classification accuracy or physical latency.

### Return to FP32 after any prefix

[Proof and counterexample](parts/recovery.tex) · [Two-block Python example and measured tables](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/f97368ae5d4a880c1720ba858d42f0d572f59e7e/reports/statistics/2026-12-28-layout-dispatch/recovery)

For a fixed execution configuration, query the compiled menu before
selecting precision. Mask 0 always remains legal. Check 41 allows
conditional choices, check 42 compares independent constructions and
check 43 verifies the actual two-byte dispatch slots against competing
layout paths. The guarantee concerns the realized precision plan.
A change of execution configuration during the run can invalidate it.

### One controller for multiple plans

[Derivation](parts/common.tex) · [Coverage thresholds](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e52d16a5314bc6001bab7399e3267529dd02d2fc/reports/statistics/2026-12-28-layout-dispatch/recovery/README.md#allowing-a-bounded-excess)

If the next request is not known at launch, use the common budget in
check 44. Pricing each word separately can underestimate the necessary
allowance even when all individual checks include FP32 recovery.

## Precision modes

[Four modes at delay two](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/alphabets.md) · [Proof and profiles](parts/repertoires.tex)

Check 35 constructs one policy per known table with masks 0, 3, 5 and 7.
All 16 ResMLP profiles admit the same set. Four binary conflicts exclude
the other masks and one forces the two-request delay. Profiles are known
when compiling each policy. The controller must keep 0 and 7 and use the
same repertoire at every block. The test makes no accuracy claim.

## Initial messages

[Initial message sizes and physical replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice) · [Two-layout proof](parts/advice.tex)

A producer with the entire plan can trade advance information for
fewer future reads. On the two ResMLP profiles with two CPU threads,
zero preview needs six extra bits. With one future request the minimum
is three or two bits, with two future requests it is one bit. The
decoder still receives every mask. The lower certificate consists of
mutually incompatible words. The upper check covers all words. A
separate live test checks 1,350 pairs of outputs on 135 witnesses.
The physical test compares decisions and results, not inference speed.

[Cost of shorter messages](parts/message-loss.tex) · [Thresholds and executable check](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice#what-does-one-fewer-bit-cost)

Check 14 tests all bit budgets and 720 small policy covers. Five bits
at zero preview incur at least 20,871 and 19,805 profiled nanoseconds
in the worst case on the two-thread ResMLP profiles. The supplement
explains why a conflict graph alone fails at positive budgets.

## Joint transmission

[Joint codes](parts/packets.tex) · [Packed streaming tables](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice#can-the-message-share-its-bits-with-the-requests)

Open `docs/layout-stream.html` in the verification archive to change any
of the 36 precision flags and decode the packets one block at a time.
[Sharp bound across price tables](parts/packets.tex) · [Extremal chain](https://github.com/Vokerlee/inference-tensor-graph-experiments/blob/e9eba2d583ccaa82d45fa530940be881c5edb778/scripts/layout_joint_bound.py)

Checks 15 to 17 recover each request and an optimal kernel in the
same stream. For two-thread ResMLP the minimum first read with a
37-bit payload is six or seven bits at three further bits per block.
The producer sees the whole plan. The 1,350 physical comparisons
use the separate-message protocol, not the new bitstream.

Check 18 tests the uniform bound against 640 budget boundaries and
16 independent decoding-tree enumerations. With 12 three-bit requests
and one extra bit, eight bits suffice up front even for the most
demanding cost table. Codes may depend on the table.

[Sender lookahead](parts/sender.tex) · [Packed endpoints and records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice/source/clustered/README.md)

Checks 22–27 establish the partition criterion and replay earlier
designs. Checks 28–31 reconstruct both 37-bit codes with a three-request
sender. They attain the shortest initial reads of six and seven bits.
Fixed-position flags plus one hint require at least nine and eight,
even with full preview. In single-threaded measurements the receiver
alone was faster than direct dispatch and both endpoints together
were slower.

### Byte transfers

[Five-byte interface](parts/bytes.tex) · [Raw flag conflicts](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice/bytes.md)

Checks 19 and 20 verify when the fifth byte must arrive. On ResMLP 2 A
the latest possible block is 11 with joint coding and 10 when the 36
flags keep fixed positions beside four unrestricted bits. This is a
deadline guarantee. Both representations carry five bytes.

[Five freely placed bytes](parts/bytes.tex) · [Code and conflicts](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice/source/calendar.md)

Check 32 compares joint encoding and fixed positions for the original
flags at equal byte budgets. The minimum sender lead falls from four
requests to three in 2 A. Both schemes attain three in 2 B. The result
concerns the arrival of information and assumes no transport latency.

## Executable coverage

[Minimum executable tests](parts/coverage.tex) · [Coverage and CPU records](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/advice/suites/README.md)

Check 21 verifies 1,764 complete plans and eight matching lower bounds.
A separate 1,350 executions use the original message witnesses with ten
images per witness. The new suites test all 5,440 valid transitions on
one image per plan.

## Uncertain prices

[Two unknown price profiles](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/hidden)
give different guarantees for shared layouts and shared kernels. In
two-thread ResMLP, two words that agree on ten requests force opposite
layouts after block three. A standalone check enumerates every layout
route for those words. The scope is a pair of finite price tables.

[One- and two-word certificates against fixed price mixtures](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/mixtures)
compare shared dispatch with an offline competitor allowed favorable ties.

[Sensitivity to timing changes](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/drift) · [Margin proof](parts/compatibility.tex)

With one thread, one request of preview reaches the best possible
margin for a common multiplier per ResMLP block. Varying individual
prices gives a much smaller margin. The threshold is defined by the
original fixed-weight budget. It does not predict actual timing drift.

[Later measurements and live replay](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch/chronology)
check all-word agreement with an offline planner and show where
fitted bounds stop applying.

## Build and evidence

Run `make -C publications/layout-lookahead` from the repository root.
This requires GNU Make, curl, sha256sum, latexmk, pdfLaTeX, TikZ and
booktabs. The first build retrieves a checksum-pinned Springer LLNCS
class from CTAN. To use the same release offline, place the verified
class in `build/llncs.cls`. The paper is `publications/layout-lookahead.pdf`.
The separate `publications/layout-lookahead-sensitivity.pdf` retains
the hidden-price analysis and the chronological test.
The proof workflow also checks the log and exports page previews.

- [Captured prices and full inference](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-lookahead)
- [Certificates, exact counts and native latency](https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/e9eba2d583ccaa82d45fa530940be881c5edb778/reports/statistics/2026-12-28-layout-dispatch)

## Source archive

The proof job produces a source ZIP for the proceedings article.
Use the entry file specified in `BUILD.txt`. A clean build with the
listed TeX packages needs no class download. The workflow compares
extracted text and a rendering of every page with the original build.
The source archive excludes reviewer notes and build logs.

## INTELS 2027

Use the [conference template](https://intels-conf.ru/welcome/submission-and-registration/)
from UConfy. The INTELS target reads the original class from the supplied
archive and checks its SHA-256. It requires the New TX fonts, pdfLaTeX,
latexmk, TikZ and unzip. From this directory run

```sh
make intels TEMPLATE=/path/to/ProceedingsLaTeX2epackage.zip
```

The manuscript is `../layout-lookahead-intels.pdf`. The inputs include
`intels.tex`, `article.tex`, `preamble.tex`, the parts read by the article
and the verified class in `build/intels/`. The class writes the figure
descriptions to `build/intels/DescriptionTexts.txt`. A regular `make`
keeps the existing proof and supplement independent of this template.
