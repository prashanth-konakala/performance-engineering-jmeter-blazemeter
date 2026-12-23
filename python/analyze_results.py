"""Analyse a JMeter .jtl/CSV result file. No third-party packages needed.

Usage: python3 analyze_results.py examples/sample_results.csv
Expected columns include: timeStamp, elapsed, label, responseCode, success
"""
import csv
import math
import sys
from collections import defaultdict


def percentile(sorted_values, pct):
    if not sorted_values:
        return 0.0
    rank = math.ceil(pct / 100 * len(sorted_values))
    return sorted_values[max(0, min(rank, len(sorted_values)) - 1)]


def analyse(rows):
    by_label = defaultdict(list)
    errors = defaultdict(int)
    for row in rows:
        label = row.get("label", "all")
        by_label[label].append(float(row["elapsed"]))
        if str(row.get("success", "true")).lower() != "true":
            errors[label] += 1
    summary = {}
    for label, values in by_label.items():
        ordered = sorted(values)
        summary[label] = {
            "samples": len(values),
            "error_rate_pct": round(100 * errors[label] / len(values), 2),
            "mean_ms": round(sum(values) / len(values), 1),
            "p50_ms": percentile(ordered, 50),
            "p95_ms": percentile(ordered, 95),
            "p99_ms": percentile(ordered, 99),
            "max_ms": ordered[-1],
        }
    return summary


def main(argv):
    if len(argv) != 2:
        print("Usage: analyze_results.py <results.jtl|csv>")
        return 2
    with open(argv[1], newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for label, stats in sorted(analyse(rows).items()):
        print(label, stats)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
