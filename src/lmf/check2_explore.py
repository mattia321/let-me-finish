"""Exploratory, written after check 2's result: how much of it could come from who is speaking or the recording?

Reads interim/check2/scores.csv (no audio, no training).   python -m lmf.check2_explore
"""
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from .check2 import OUT, bootstrap

SYSTEMS = ("model", "control_silence_only", "smart_turn_0.2", "silence_length")


def within(p, group, n=2000, seed=0):
    """AUC over block/ending pairs from the same `group` only, with a 95 % interval over groups."""
    rows = []
    for _, d in p.groupby(group):
        pairs = int((d.label == 0).sum() * (d.label == 1).sum())
        if pairs:
            rows.append([pairs] + [pairs * roc_auc_score(d.label, d[s]) for s in SYSTEMS])
    a = np.array(rows)
    b = a[np.random.default_rng(seed).integers(0, len(a), (n, len(a)))].sum(1)
    print(f"within the same {group}: {len(a)} groups, {int(a[:, 0].sum())} pairs")
    vals = {s: (a[:, i].sum() / a[:, 0].sum(), b[:, i] / b[:, 0]) for i, s in enumerate(SYSTEMS, 1)}
    for s, (v, bs) in vals.items():
        print("  %-22s %.3f [%.3f, %.3f]" % (s, v, *np.percentile(bs, [2.5, 97.5])))
    for s in SYSTEMS[1:]:
        d = vals["model"][1] - vals[s][1]
        print("  model - %-14s %+.3f [%+.3f, %+.3f]" % (s, vals["model"][0] - vals[s][0], *np.percentile(d, [2.5, 97.5])))


def main():
    p = pd.read_csv(OUT / "scores.csv")
    scores = {s: p[s].to_numpy() for s in SYSTEMS}
    _, gain = bootstrap(p.label.to_numpy(), scores, p.speaker.to_numpy(), ("control_silence_only",))
    print("all pauses, model - control %+.3f [%+.3f, %+.3f]" % gain["model", "control_silence_only"])
    p["episode"] = p["show"] + "/" + p["ep"].astype(str)
    within(p, "speaker")
    within(p, "episode")


if __name__ == "__main__":
    main()
