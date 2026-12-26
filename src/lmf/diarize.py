"""Who speaks when, per episode, with pyannote community-1 (CC BY 4.0, gated). Used to find real turn endings.

Runs in its own environment (venv-diar), because pyannote needs other library versions than the rest of the code.
One JSON file per episode in interim/diar, so a stopped run continues where it was.

  python -m lmf.diarize --one     shortest episode only: prints speed and graphics memory
  python -m lmf.diarize           the episodes of the test candidates that are not done yet
"""
import argparse
import json
import time

import soundfile as sf
import torch
from pyannote.audio import Pipeline

from .paths import AUDIO, INTERIM, SR

MODEL = "pyannote/speaker-diarization-community-1"
OUT = INTERIM / "diar"


def segments(annotation):
    return [[round(s.start, 3), round(s.end, 3), who] for s, _, who in annotation.itertracks(yield_label=True)]


def run(pipe, path):
    # Read here instead of letting pyannote decode the file: no ffmpeg needed.
    x, sr = sf.read(str(path), dtype="float32", always_2d=True)
    if sr != SR:
        raise ValueError(f"{path}: {sr} Hz, expected {SR}")
    out = pipe({"waveform": torch.from_numpy(x.T), "sample_rate": sr})
    return dict(seconds=round(len(x) / sr, 2), model=MODEL, turns=segments(out.speaker_diarization),
                exclusive=segments(out.exclusive_speaker_diarization))


def main(one=False):
    if not torch.cuda.is_available():
        raise SystemExit("No graphics card found; on the processor this would take days.")
    ids = (INTERIM / "test_candidate_ids.txt").read_text().split()
    episodes = {tuple(i.split("_")[:2]) for i in ids}   # id = show_episode_start
    todo = [(AUDIO / show / f"{ep}.wav", OUT / f"{show}_{ep}.json") for show, ep in episodes]
    todo = sorted(((p, o) for p, o in todo if not o.exists()), key=lambda t: t[0].stat().st_size)
    if one:
        todo = todo[:1]
    OUT.mkdir(parents=True, exist_ok=True)
    pipe = Pipeline.from_pretrained(MODEL)
    pipe.to(torch.device("cuda"))
    failed = 0
    for n, (path, out) in enumerate(todo, 1):
        t = time.time()
        try:
            r = run(pipe, path)
        except Exception as e:  # one bad episode must not stop a night's run; it is listed and retried next time
            failed += 1
            print(f"{n}/{len(todo)} FAILED {out.stem}: {type(e).__name__}: {e}", flush=True)
            torch.cuda.empty_cache()
            continue
        tmp = out.with_suffix(".tmp")
        tmp.write_text(json.dumps(r), encoding="utf-8")
        tmp.replace(out)
        took = time.time() - t
        print(f"{n}/{len(todo)} {out.stem}: {r['seconds'] / 60:.0f} min in {took:.0f} s "
              f"({r['seconds'] / took:.0f}x), {len({s[2] for s in r['turns']})} speakers, "
              f"{torch.cuda.max_memory_allocated() / 1e9:.1f} GB", flush=True)
    print(f"finished: {len(todo) - failed} ok, {failed} failed", flush=True)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--one", action="store_true")
    main(a.parse_args().one)
