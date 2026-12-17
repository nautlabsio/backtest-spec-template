"""<Idea name> — test script.

Reads 1-minute bars you supply (no data ships with this template), applies the rule
from SPEC.md exactly, and writes one row per trade with its result in R, after costs,
to trades.csv. Then run:

    python3 nulltest.py --trades trades.csv --universe random_entries.csv --configs-tried N

nulltest: https://github.com/nautlabsio/nulltest
"""
import csv
import sys


def load_bars(path):
    """Return a list of bars. Adapt to your data: time, open, high, low, close, volume."""
    raise NotImplementedError("load your 1-minute bars here")


def trades(bars):
    """Apply the SPEC rule. Yield dicts with at least: entry_time, exit_time, r_multiple (after costs)."""
    raise NotImplementedError("write the rule from SPEC.md here, exactly as written")


def main():
    bars = load_bars(sys.argv[1])
    with open("trades.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["entry_time", "exit_time", "r_multiple"])
        w.writeheader()
        for t in trades(bars):
            w.writerow(t)


if __name__ == "__main__":
    main()
