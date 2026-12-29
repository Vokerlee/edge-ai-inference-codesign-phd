"""Reproduce the export speedups from paired timings in the verification ZIP."""

import argparse
import csv
import json
from pathlib import Path
from statistics import median
import sys
from zipfile import ZipFile


ROOT = "reports/statistics/2026-12-28-pbqp-export"
KIT = Path(__file__).parent / "verification" / "pbqp-verification.zip"
MODELS = ("TAESD3", "TAEF1")


def paired_rounds(archive, model, experiment, filename, count):
    records = json.loads(archive.read(f"{ROOT}/{experiment}/{model.lower()}/{filename}"))
    if len(records) != count + 1:
        raise ValueError(f"{model} {experiment}: expected a warm-up and {count} rounds")
    # Methods within a round process the same input and must produce the same file.
    for field in ("costs", "assignments", "hash"):
        if len({method[field] for row in records for method in row.values()}) != 1:
            raise ValueError(f"{model} {experiment}: {field} differs between runs")
    return records[1:]


def export_results(archive, pairs):
    measurements = {}
    for model in MODELS:
        schedules = paired_rounds(archive, model, "schedules", "comparison.json", 5)
        confirmation = paired_rounds(archive, model, "confirm", "volume.json", 12)
        comparisons = (
            ("One to four workers", "Export", schedules, "serial", "folded", "total", 2),
            ("Physical to volume order", "Export", confirmation, "fixed", "volume", "total", 3),
            ("Reduced triples to residual search", "Graphs with setup", confirmation,
             "reduced", "volume", "allocation", 2),
            ("Reduced triples to residual search", "Export", confirmation,
             "reduced", "volume", "total", 2),
        )
        for change, interval, rounds, baseline, candidate, field, digits in comparisons:
            ratios = []
            for index, row in enumerate(rounds, start=1):
                before, after = row[baseline][field], row[candidate][field]
                if min(before, after) <= 0:
                    raise ValueError(f"{model}: nonpositive {field} time")
                ratios.append(before / after)
                if pairs:
                    pairs.writerow([change, interval, model, index, baseline, candidate,
                                    before, after, before / after])
            measurements.setdefault((change, interval), []).append(f"{median(ratios):.{digits}f}")
    return measurements


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", action="store_true", help="show individual paired timings")
    args = parser.parse_args()
    output = csv.writer(sys.stdout, lineterminator="\n")
    if args.pairs:
        output.writerow(["Change", "Timed work", "Model", "Round", "Baseline", "Candidate",
                         "Baseline ns", "Candidate ns", "Ratio"])
    with ZipFile(KIT) as archive:
        results = export_results(archive, output if args.pairs else None)
    if not args.pairs:
        output.writerow(["Change", "Timed work", *MODELS])
        for (change, interval), values in results.items():
            output.writerow([change, interval, *values])


if __name__ == "__main__":
    main()
