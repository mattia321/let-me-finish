"""Find silent pauses inside clips that SEP-28k annotators labelled as blocks (or natural pauses).

The voice detector runs on the clip plus some seconds around it, so a pause that starts or ends outside the 3 s clip
keeps its real length. A label covers the whole clip, so a pause found here is a CANDIDATE until someone listens to it.

  python -m lmf.pauses            # writes interim/pauses.csv and prints counts
"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor

import pandas as pd

from .paths import AUDIO, INTERIM, LABELS, LIVE_SHOWS, SR

BEFORE, AFTER = 10.0, 8.0   # seconds of audio read around each clip
CACHE = INTERIM / "pauses"
MIN_PAUSE = 0.3             # seconds
MIN_OVERLAP = 0.2           # seconds of the pause that must lie inside the labelled clip


def gaps(speech, min_pause=MIN_PAUSE):
    """Silences between consecutive speech segments [(start, end), ...] in seconds. Needs speech on both sides."""
    out = []
    for (_, end), (start, _) in zip(speech, speech[1:]):
        if start - end >= min_pause:
            out.append((end, start))
    return out


def in_clip(gap, clip, min_overlap=MIN_OVERLAP):
    return min(gap[1], clip[1]) - max(gap[0], clip[0]) >= min_overlap


def cap_share(counts, share):
    """Largest usable total when no single speaker may supply more than `share` of it."""
    counts = [c for c in counts if c > 0]
    total = sum(counts)
    while total:
        capped = sum(min(c, int(share * total)) for c in counts)
        if capped == total:
            return total
        total = capped
    return 0


_vad = None


def speech_segments(audio):
    global _vad
    import torch
    from silero_vad import get_speech_timestamps, load_silero_vad
    if _vad is None:
        torch.set_num_threads(1)
        _vad = load_silero_vad(onnx=True)
    ts = get_speech_timestamps(torch.from_numpy(audio), _vad, sampling_rate=SR, min_silence_duration_ms=100,
                               min_speech_duration_ms=100, speech_pad_ms=0)
    return [(t["start"] / SR, t["end"] / SR) for t in ts]


def merge(windows):
    """Join overlapping (start, end) windows so shared audio is processed once."""
    out = []
    for a, b in sorted(windows):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def episode_pauses(job):
    """Pauses of one episode. The result is saved per episode, so a stopped run continues where it was."""
    import soundfile as sf
    show, ep, clips = job
    done = CACHE / f"{show}_{ep}.json"
    if done.exists():
        return json.loads(done.read_text(encoding="utf-8"))
    rows = []
    with sf.SoundFile(str(AUDIO / show / f"{ep}.wav")) as f:
        for t0, t1 in merge([(max(0.0, c["Start"] / SR - BEFORE), c["Stop"] / SR + AFTER) for c in clips]):
            f.seek(int(t0 * SR))
            x = f.read(int((t1 - t0) * SR), dtype="float32")
            found = [(s + t0, e + t0) for s, e in gaps(speech_segments(x))]
            for c in clips:
                a, b = c["Start"] / SR, c["Stop"] / SR
                if a < t0 or b > t1:
                    continue
                for g in found:
                    if in_clip(g, (a, b)):
                        rows.append(dict(show=show, ep=ep, clip=c["ClipId"], speaker=c["speaker"],
                                         split=c["SEP28k-E"], block=c["Block"], natural=c["NaturalPause"],
                                         start=round(g[0], 3), end=round(g[1], 3), dur=round(g[1] - g[0], 3)))
    tmp = done.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows), encoding="utf-8")
    tmp.replace(done)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    c = pd.read_csv(LABELS / "SEP-28k-Extended_clips.csv", skipinitialspace=True)
    c = c[c.Show.isin(LIVE_SHOWS) & ((c.Block >= 2) | (c.NaturalPause >= 2)) & (c.Music == 0)]
    CACHE.mkdir(parents=True, exist_ok=True)
    jobs, missing = [], []
    for (show, ep), g in c.groupby(["Show", "EpId"]):
        (jobs if (AUDIO / show / f"{ep}.wav").exists() else missing).append((show, ep, g.to_dict("records")))
    with ProcessPoolExecutor(a.workers) as ex:
        rows = [r for rs in ex.map(episode_pauses, jobs) for r in rs]
    # Neighbouring clips can contain the same pause: keep the one with the stronger block label.
    p = pd.DataFrame(rows).sort_values("block", ascending=False).drop_duplicates(["show", "ep", "start"])
    p = p.sort_values(["show", "ep", "start"]).reset_index(drop=True)
    p["kind"] = "both"
    p.loc[(p.block >= 2) & (p.natural < 2), "kind"] = "block"
    p.loc[(p.block < 2), "kind"] = "natural"
    p.to_csv(INTERIM / "pauses.csv", index=False)
    print("episodes used", len(jobs), "missing", len(missing), "clips", sum(len(j[2]) for j in jobs))
    print("block clips", int((c.Block >= 2).sum()), "| pauses", p.kind.value_counts().to_dict())
    b = p[p.block >= 2]
    for t in (0.3, 0.5, 0.7, 1.0, 1.5, 2.5):
        print(f"block pauses >= {t} s:", b[b.dur >= t].groupby("split").size().to_dict())
    tr = b[b.split != "test"].groupby("speaker").size()
    print("train+validation block pauses", int(tr.sum()), "| usable with the 10% speaker cap", cap_share(tr, 0.10))
    te = b[b.split == "test"]
    print("test candidates", len(te), "from", te.speaker.nunique(), "speakers")


if __name__ == "__main__":
    main()
