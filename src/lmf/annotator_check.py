"""Compare the final test's labels with the people who annotated SEP-28k: how many of three heard a block in the clip.

  python -m lmf.annotator_check <folder of the final test>

Their vote covers a 3 s clip, not the pause, so this is a rough check. It was made after the result was known.
"""
import sys
from pathlib import Path

import pandas as pd

from .final_test import BLOCK, boot, show, smart_cuts, smart_delay, timer_cuts


def main(folder):
    d = pd.read_csv(Path(folder) / "scores.csv")
    d["is_block"] = d.label.isin(BLOCK)
    print("| Annotators who heard a block in the clip | Pauses | Labelled as a block |\n|---|---|---|")
    for n, g in d.groupby("block"):
        print(f"| {n} of 3 | {len(g)} | {int(g.is_block.sum())} = {g.is_block.mean():.0%} |")
    b = d[d.is_block & (d.block >= 2)]
    delay = smart_delay(d[d.label == "real_ending"])
    diff = timer_cuts(b, delay) - smart_cuts(b)
    lo, hi = boot(b, diff)
    print(f"\nBlocks that at least 2 annotators heard too: timer 0.7 s {show(b, timer_cuts(b, 0.7))}, Smart Turn as shipped "
          f"{show(b, smart_cuts(b))}, timer at the same mean delay ({delay:.2f} s) {show(b, timer_cuts(b, delay))}, "
          f"difference {100 * diff.mean():+.0f} points [{100 * lo:+.0f}, {100 * hi:+.0f}].")


if __name__ == "__main__":
    main(sys.argv[1])
