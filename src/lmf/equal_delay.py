"""Compare Smart Turn with a timer that waits equally long on average, from the saved scores of a final test.

  python -m lmf.equal_delay <folder of the final test>

Each time limit is compared twice: with the mean delay on the hand- or AI-labelled endings, and with the one on the endings
found by speaker detection (docs/experiments/2026-12-26-1342-mattia-reply-delay.md). Only "3 s, as shipped" was planned
before the test. The shorter limits were compared after the result was known: they are an observation, not a test.
"""
import sys
from pathlib import Path

import pandas as pd

from .final_test import BLOCK, boot, show, smart_cuts, smart_delay, timer_cuts

DETECTED = {1.0: 0.62, 1.5: 0.88, 2.0: 1.14, 3.0: 1.66}


def main(folder):
    d = pd.read_csv(Path(folder) / "scores.csv")
    b, ends = d[d.label.isin(BLOCK)], d[d.label == "real_ending"]
    print("| Smart Turn limit | Delay from | Mean delay | Smart Turn ends | Timer with that delay ends | Timer minus Smart Turn |\n"
          "|---|---|---|---|---|---|")
    for limit in sorted(DETECTED, reverse=True):
        for source, delay in ((f"{len(ends)} labelled endings", smart_delay(ends, limit)), ("778 detected endings", DETECTED[limit])):
            diff = timer_cuts(b, delay) - smart_cuts(b, limit)
            lo, hi = boot(b, diff)
            print(f"| {limit} s | {source} | {delay:.2f} s | {show(b, smart_cuts(b, limit))} | {show(b, timer_cuts(b, delay))} | "
                  f"{100 * diff.mean():+.0f} points [{100 * lo:+.0f}, {100 * hi:+.0f}] |")


if __name__ == "__main__":
    main(sys.argv[1])
