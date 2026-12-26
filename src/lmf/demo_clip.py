"""Run both systems on one recording and write the clip file for the demo page (demo/README.md, "Load evaluated clip").

Same rules as the final test: 0.7 s timer; Smart Turn asked 0.2 s into each silence, turn ends anyway after 3 s of silence.
The recording needs about 4 s of quiet at the end. Only recordings made by the team, or with written permission.

  python -m lmf.demo_clip <recording> <out.json> "<label shown on the page>" "text before the pause" "text after it" ...

Also writes <out>.wav, which is what the page plays. Without texts it only prints the speech parts it found.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

from .final_test import ASK, SHIPPED, THRESHOLD
from .pauses import speech_segments
from .paths import SR

TIMER = 0.7


def join(speech, least=0.3):
    """Speech parts, ignoring gaps shorter than `least` seconds (the shortest pause in the test set)."""
    out = [list(speech[0])] if speech else []
    for a, b in speech[1:]:
        if a - out[-1][1] < least:
            out[-1][1] = b
        else:
            out.append([a, b])
    return out


def decide(speech, length, ask):
    """(timer, smart, scores): when each system ends the turn, None if it never does. `ask(t)` is P(finished) at time t."""
    ends = [(b, (speech[i + 1][0] if i + 1 < len(speech) else length)) for i, (_, b) in enumerate(speech)]
    timer = next((b + TIMER for b, nxt in ends if nxt - b >= TIMER), None)
    smart, scores = None, []
    for b, nxt in ends:
        if nxt - b < ASK:
            continue
        scores.append((b + ASK, ask(b + ASK)))
        if scores[-1][1] > THRESHOLD:
            smart = b + ASK
        elif nxt - b >= SHIPPED:
            smart = b + SHIPPED
        if smart is not None:
            break
    return timer, smart, scores


def outcome(t, speech):
    return "no decision" if t is None else "cut" if speech[-1][1] > t else "done"


def main(path, out=None, label=None, *texts):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).copy()
    speech, length = join(speech_segments(x)), len(x) / SR
    print("speech:", [(round(a, 2), round(b, 2)) for a, b in speech], f"length {length:.2f} s")
    from .smart_turn import SmartTurn
    st = SmartTurn()
    timer, smart, scores = decide(speech, length, lambda t: float(st([x[:int(t * SR)]])[0]))
    for name, t in (("timer", timer), ("Smart Turn", smart)):
        print(f"{name}: {outcome(t, speech)}" + ("" if t is None else f" at {t:.2f} s"))
    print("P(finished):", [(round(t, 2), round(p, 3)) for t, p in scores])
    if not texts:
        return
    if len(texts) != len(speech):
        raise SystemExit(f"{len(texts)} texts for {len(speech)} speech parts")
    r = lambda t: None if t is None else round(t, 3)
    clip = dict(title=label[:90], duration=r(length),
                speech=[dict(start=r(a), end=r(b), text=t) for (a, b), t in zip(speech, texts)],
                fixedDecision=r(timer), fixedOutcome=outcome(timer, speech), adaptiveDecision=r(smart),
                adaptiveOutcome=outcome(smart, speech), reply="Timer set for ten minutes.",
                provenance=f"{label}. Decisions computed by lmf.demo_clip from this recording.",
                scores=[dict(time=r(t), probability=round(p, 4)) for t, p in scores])
    Path(out).write_text(json.dumps(clip, indent=1, ensure_ascii=False), encoding="utf-8")
    sf.write(str(Path(out).with_suffix(".wav")), x, SR)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(*sys.argv[1:])
