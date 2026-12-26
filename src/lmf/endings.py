"""Second estimate of the reply delay: real endings found by speaker detection instead of by ear.

A real ending is a silence with one person speaking for at least 2 s before it and another person for at least 2 s after it.
Test episodes only, at most 10 endings per episode, chosen at random. Needs the files written by lmf.diarize.

  python -m lmf.endings
"""
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import soundfile as sf

from .check1 import score
from .final_test import ASK, FALLBACKS, SHIPPED, THRESHOLD, show, smart_delay
from .paths import AUDIO, INTERIM, SR
from .pauses import gaps, speech_segments

TURN, SLACK, PER_EPISODE = 2.0, 0.5, 10


def changes(turns):
    """(end, start) of neighbouring turns by different people, both at least TURN s long. Turns by one person are joined."""
    joined = []
    for a, b, who in sorted(turns):
        if joined and joined[-1][2] == who:
            joined[-1][1] = max(b, joined[-1][1])
        else:
            joined.append([a, b, who])
    return [(x[1], y[0]) for x, y in zip(joined, joined[1:]) if x[1] - x[0] >= TURN and y[1] - y[0] >= TURN]


def episode(path):
    show_, ep = path.stem.rsplit("_", 1)
    found = changes(json.loads(path.read_text(encoding="utf-8"))["exclusive"])
    np.random.default_rng(int(ep)).shuffle(found)
    rows = []
    with sf.SoundFile(str(AUDIO / show_ / f"{ep}.wav")) as f:
        for end, start in found:
            if len(rows) == PER_EPISODE:
                break
            # The voice detector gives the exact silence, as for the test pauses; it must lie at the change of speaker.
            t0 = max(0.0, min(end, start) - 10)
            f.seek(int(t0 * SR))
            x = f.read(int((max(end, start) + 8 - t0) * SR), dtype="float32")
            near = [(a + t0, b + t0) for a, b in gaps(speech_segments(x))
                    if a + t0 <= max(end, start) + SLACK and b + t0 >= min(end, start) - SLACK]
            if near:
                a, b = max(near, key=lambda g: g[1] - g[0])
                rows.append(dict(show=show_, ep=int(ep), speaker=path.stem, start=round(a, 3), end=round(b, 3),
                                 dur=round(b - a, 3)))
    return score(rows)


def main(workers=5):
    files = sorted((INTERIM / "diar").glob("*.json"))
    with ProcessPoolExecutor(workers) as ex:
        d = pd.DataFrame([r for rows in ex.map(episode, files) for r in rows])
    d.to_csv(INTERIM / "endings.csv", index=False)
    print(f"{len(d)} endings from {d.speaker.nunique()} of {len(files)} episodes, median silence {d.dur.median():.2f} s")
    print(f"Smart Turn recognises the ending at {ASK} s: {show(d, (d['p0.2'] > THRESHOLD).to_numpy(float))} (intervals over episodes)")
    for f in FALLBACKS:
        print(f"mean delay with a {f} s limit{' (as shipped)' if f == SHIPPED else ''}: {smart_delay(d, f):.2f} s")


if __name__ == "__main__":
    main()
