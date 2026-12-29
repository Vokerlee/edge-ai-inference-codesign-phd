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


def schedule_trials(archive, model):
    """Match the timed solver input to the graph used to count ideal rounds."""
    name = model.lower()
    raw = json.loads((KIT.parent / f"{name}-native.json").read_bytes())
    graph = f"reports/statistics/2026-12-28-pbqp-geometry/races/{name}/race.json"
    if raw["name"] != name or raw["sample"] != json.loads(archive.read(graph))["sample"]:
        raise ValueError(f"{model}: timing and graph samples differ")
    trials = raw["trials"]
    if len(trials) != 15:
        raise ValueError(f"{model}: expected 15 paired timing trials")
    return trials


def schedule_results(archive):
    """Separate the median time from the number of faster paired trials."""
    names = {
        "static1": "One fixed order",
        "static2": "Two orders racing",
        "static4": "Four orders racing",
        "trace": "Trace",
        "volume": "Volume",
        "serial": "Volume, one worker",
    }
    samples = [schedule_trials(archive, model) for model in MODELS]
    columns = [f"{model} {field}" for model in MODELS
               for field in ("search ms", "total ms", "faster than volume")]
    yield ["Schedule", *columns]
    for key, name in names.items():
        row = [name]
        for trials in samples:
            search = [t[key]["solve"] for t in trials]
            total = [t[key]["full"] for t in trials]
            faster = sum(t[key]["full"] < t["volume"]["full"] for t in trials)
            row.extend([f"{median(search) / 1e6:.3f}", f"{median(total) / 1e6:.3f}", faster])
        yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--schedules", action="store_true", help="compare paired batch schedules")
    mode.add_argument("--pairs", action="store_true", help="show individual paired timings")
    args = parser.parse_args()
    output = csv.writer(sys.stdout, lineterminator="\n")
    if args.schedules:
        with ZipFile(KIT) as archive:
            output.writerows(schedule_results(archive))
        return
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
