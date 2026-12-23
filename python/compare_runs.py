"""Compare p95/error rate between two result files (regression check)."""
import csv
import sys

from analyze_results import analyse


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return analyse(list(csv.DictReader(fh)))


def main(argv):
    if len(argv) != 3:
        print("Usage: compare_runs.py <baseline.csv> <candidate.csv>")
        return 2
    base, cand = load(argv[1]), load(argv[2])
    for label in sorted(set(base) | set(cand)):
        b, c = base.get(label, {}), cand.get(label, {})
        print(f"{label}: p95 {b.get('p95_ms')} -> {c.get('p95_ms')} ms, "
              f"errors {b.get('error_rate_pct')}% -> {c.get('error_rate_pct')}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
