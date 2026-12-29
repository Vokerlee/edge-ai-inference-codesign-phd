"""Reproduce the kernel selection comparison from paired image records."""

import argparse
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path
from statistics import median
import sys
from zipfile import ZipFile


KIT = Path(__file__).parent / "verification" / "layout-verification.zip"
RECORDS = "reports/statistics/2026-12-28-layout-dispatch/labeled/policies/last/final.jsonl.gz"
METHODS = {"fixed": "Fixed schedule", "hand": "One change, local", "once": "One change, compiled"}


def image_records(archive):
    seen = set()
    with archive.open(RECORDS) as source, gzip.open(source, "rt", encoding="utf-8") as stream:
        for record in stream:
            filename, label, rank, methods = json.loads(record)
            if filename in seen or rank <= 810:
                raise ValueError(f"Unexpected image: {filename}")
            seen.add(filename)
            if methods["hand"][:3] != methods["once"][:3]:
                raise ValueError(f"Votes, tests or prediction differ for {filename}")
            yield filename, label, methods
    if len(seen) != 1369:
        raise ValueError(f"Expected 1369 distinct images, read {len(seen)}")


def compare_images(archive, pairs):
    ratios = {key: [] for key in METHODS}
    correct = dict.fromkeys(METHODS, 0)
    excess = dict.fromkeys(METHODS, 0)
    for filename, label, methods in image_records(archive):
        reference_price = methods["fixed"][3]
        reference_time = median(methods["fixed"][-1])
        for key, name in METHODS.items():
            votes, tests, prediction, price, optimum, times = methods[key]
            if len(times) != 3 or min(times) <= 0 or price < optimum:
                raise ValueError(f"Invalid record for {filename}, {name}")
            # Elapsed time and table price have the same unit but different meanings.
            ratio = reference_time / median(times)
            ratios[key].append(ratio)
            correct[key] += prediction == label
            excess[key] += price > reference_price
            if pairs:
                pairs.writerow([filename, name, label, prediction, *times, ratio,
                                reference_price, price, optimum])
    for key, name in METHODS.items():
        yield [name, f"{median(ratios[key]):.3f}", f"{correct[key]:,}", f"{excess[key]:,}"]


def vote_groups(archive):
    """Distinguish a skipped test from a veto, then compare price and time."""
    yield ["Block 1", "Block 6", "Block 7", "Images", "Fixed price ns",
           "Local minus fixed ns", "Compiled minus fixed ns",
           "Local slower", "Compiled slower"]
    groups = defaultdict(list)
    for filename, _, methods in image_records(archive):
        votes, tests = methods["once"][:2]
        decisions = tuple(str((votes >> i) & 1) if tests & (1 << i) else "-"
                          for i in (0, 5, 6))
        first, sixth, seventh = decisions
        if "-" in (first, sixth) or (seventh == "-") != (sixth == "0"):
            raise ValueError(f"Unexpected activation tests for {filename}")
        fixed, local, compiled = (methods[k] for k in ("fixed", "hand", "once"))
        key = (*decisions, fixed[3], local[3] - fixed[3], compiled[3] - fixed[3])
        baseline = median(fixed[-1])
        groups[key].append((median(local[-1]) > baseline, median(compiled[-1]) > baseline))
    for (first, sixth, seventh, fixed, local, compiled), times in sorted(groups.items()):
        local_slower, compiled_slower = zip(*times)
        yield [first, sixth, seventh, len(times), fixed, local, compiled,
               sum(local_slower), sum(compiled_slower)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--by-vote", action="store_true", help="compare paths by approval history")
    mode.add_argument("--pairs", action="store_true", help="show individual image comparisons")
    args = parser.parse_args()
    output = csv.writer(sys.stdout, lineterminator="\n")
    if args.by_vote:
        with ZipFile(KIT) as archive:
            output.writerows(vote_groups(archive))
        return
    if args.pairs:
        output.writerow(["Image", "Method", "Label", "Prediction", "Round 1 ns", "Round 2 ns",
                         "Round 3 ns", "Ratio", "Reference price ns", "Price ns", "Optimum ns"])
    else:
        output.writerow(["Kernel selection", "Median speedup", "Correct", "Excess"])
    with ZipFile(KIT) as archive:
        rows = list(compare_images(archive, output if args.pairs else None))
    if not args.pairs:
        output.writerows(rows)


if __name__ == "__main__":
    main()
