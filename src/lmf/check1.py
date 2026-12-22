"""Check 1 (Tue Dec 22): how often do a silence timer and Smart Turn end the turn during a block?

Only training and validation speakers are scored. Test speakers are counted in lmf.pauses, never scored here.

  python -m lmf.check1
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import soundfile as sf

from .paths import AUDIO, INTERIM, SR
from .smart_turn import SECONDS, SmartTurn

MOMENTS = (0.2, 0.4, 0.7, 1.0, 1.5, 2.5)   # seconds into the silence
PER_SPEAKER = 30   # per kind of pause, so that the two podcast hosts do not decide the result
_st = None


def score(rows):
    """Add Smart Turn's P(finished) at each moment that still lies inside the pause."""
    global _st
    _st = _st or SmartTurn(threads=2)
    out = []
    for r in rows:
        with sf.SoundFile(str(AUDIO / r["show"] / f"{r['ep']}.wav")) as f:
            for m in MOMENTS:
                if m >= r["dur"]:
                    break
                now = int((r["start"] + m) * SR)
                a = max(0, now - SECONDS * SR)
                f.seek(a)
                r[f"p{m}"] = _st([f.read(now - a, dtype="float32")])[0]
        out.append(r)
    return out


def boot(p, col, n=2000, seed=0):
    """Mean of a 0/1 column with a 95 % interval from resampling speakers."""
    g = p.groupby("speaker")[col].agg(["sum", "size"]).to_numpy(float)
    i = np.random.default_rng(seed).integers(0, len(g), (n, len(g)))
    s = g[i].sum(1)
    lo, hi = np.percentile(s[:, 0] / s[:, 1], [2.5, 97.5])
    return f"{p[col].mean():.1%} [{lo:.1%}, {hi:.1%}] n={len(p)} speakers={len(g)}"


def main(workers=5):
    p = pd.read_csv(INTERIM / "pauses.csv")
    p = p[p.split != "test"].sample(frac=1, random_state=0)
    p = p.groupby(["speaker", "kind"]).head(PER_SPEAKER).reset_index(drop=True)
    parts = [d.to_dict("records") for _, d in p.groupby(np.arange(len(p)) % (workers * 4))]
    with ProcessPoolExecutor(workers) as ex:
        p = pd.DataFrame([r for part in ex.map(score, parts) for r in part])
    p.to_csv(INTERIM / "check1_scores.csv", index=False)
    cols = [f"p{m}" for m in MOMENTS]
    p["st_first"] = p["p0.2"] > 0.5
    p["st_any"] = (p[cols] > 0.5).any(axis=1)
    p["timer07"] = p.dur >= 0.7
    top = p[p.kind == "block"].speaker.value_counts().index[:2]
    for name, d in (("block", p[p.kind == "block"]), ("block, 3 of 3 annotators", p[(p.kind == "block") & (p.block == 3)]),
                    ("block, without the 2 most frequent speakers", p[(p.kind == "block") & ~p.speaker.isin(top)]),
                    ("natural pause", p[p.kind == "natural"])):
        print(f"\n{name}")
        for lab, col in (("Smart Turn says finished at 0.2 s", "st_first"),
                         ("Smart Turn says finished at any moment", "st_any"), ("0.7 s timer fires", "timer07")):
            print(f"  {lab:40s}", boot(d, col))


if __name__ == "__main__":
    main()
