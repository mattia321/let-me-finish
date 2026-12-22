"""Check 2: does logistic regression on frozen Whisper-tiny features separate block pauses from turn endings?

Only official train and dev speakers. All choices below were fixed before the first result was seen.

- block:    pauses.csv, kind "block" (2 of 3 annotators).
- finished: no diarization exists yet, so: two neighbouring SEP-28k clips of an episode (next one starts at most
            0.5 s after the first ends) with different speakers; the VAD pause of 0.3 s or more closest to the
            boundary, at most 1 s from it. It belongs to the first speaker. A candidate, not a checked ending.
- Both: a pause in both sets is dropped; so is one whose 8 s of input touches a test speaker's clip.
  At most 30 pauses per speaker and class, and no speaker above 10 % of a class.
- Model: Whisper-tiny encoder on the last 8 s up to 0.2 s into the silence; mean of all 8 s and mean of the last 1 s.
  Standardised, L2 logistic regression, C picked inside the training folds. 10 outer folds, split by speaker.
- Metric: ROC AUC on the out-of-fold scores; 95 % intervals resample speakers.
- Pass (PLAN.md section 4): AUC gain over Smart Turn (same 0.2 s) has an interval above zero.

  python -m lmf.check2        # needs HF_HOME for Whisper-tiny; writes interim/check2/
"""
import os

os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "4"

import numpy as np
import pandas as pd
import soundfile as sf
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from .pauses import BEFORE, AFTER, cap_share, gaps, speech_segments
from .paths import AUDIO, INTERIM, LABELS, LIVE_SHOWS, SR
from .smart_turn import SECONDS, SmartTurn, last_window

OUT = INTERIM / "check2"
MOMENT = 0.2
MOMENTS = (0.2, 0.4, 0.7, 1.0, 1.5, 2.5)   # Smart Turn only, for the secondary row
FOLDS = 10
PER_SPEAKER, SHARE = 30, 0.10
CS = (1e-4, 1e-3, 1e-2, 1e-1, 1.0)


def changes(clips, max_gap=0.5):
    """(first clip, next clip) pairs of one episode where the speaker changes without a long hole. Times in s."""
    c = clips.sort_values("Start").to_dict("records")
    return [(a, b) for a, b in zip(c, c[1:])
            if a["speaker"] != b["speaker"] and b["Start"] / SR - a["Stop"] / SR <= max_gap]


def nearest_gap(found, at, reach=1.0):
    """The silence closest to time `at`, if it is at most `reach` seconds away, else None."""
    d = [(max(s - at, at - e, 0.0), abs((s + e) / 2 - at), (s, e)) for s, e in found]
    d = [x for x in d if x[0] <= reach]
    return min(d)[2] if d else None


def capped(p, seed=0):
    """At most PER_SPEAKER pauses per speaker, then no speaker above SHARE of the total."""
    p = p.sample(frac=1, random_state=seed).groupby("speaker").head(PER_SPEAKER)
    n = cap_share(p.speaker.value_counts(), SHARE)
    return p.groupby("speaker").head(int(SHARE * n))


def folds(speakers, k=FOLDS):
    """(train indices, held-out indices) with no speaker on both sides."""
    speakers = np.asarray(speakers)
    return list(GroupKFold(k).split(speakers, groups=speakers))


def finished_candidates(clips):
    rows = []
    for (show, ep), g in clips.groupby(["Show", "EpId"]):
        path = AUDIO / show / f"{ep}.wav"
        pairs = [(a, b) for a, b in changes(g) if a["SEP28k-E"] != "test" and a["Block"] < 2
                 and a["Music"] == 0 and b["Music"] == 0]
        if not pairs or not path.exists():
            continue
        with sf.SoundFile(str(path)) as f:
            for a, b in pairs:
                at = (a["Stop"] + b["Start"]) / 2 / SR
                t0 = max(0.0, a["Start"] / SR - BEFORE)
                f.seek(int(t0 * SR))
                x = f.read(int((b["Stop"] / SR + AFTER - t0) * SR), dtype="float32")
                found = [(s + t0, e + t0) for s, e in gaps(speech_segments(x))]
                gap = nearest_gap(found, at)
                if gap:
                    rows.append(dict(show=show, ep=ep, speaker=a["speaker"], split=a["SEP28k-E"],
                                     start=round(gap[0], 3), end=round(gap[1], 3),
                                     dur=round(gap[1] - gap[0], 3)))
    return pd.DataFrame(rows).drop_duplicates(["show", "ep", "start"])


def build_pauses():
    c = pd.read_csv(LABELS / "SEP-28k-Extended_clips.csv", skipinitialspace=True)
    c = c[c.Show.isin(LIVE_SHOWS)]
    fin = finished_candidates(c)
    p = pd.read_csv(INTERIM / "pauses.csv")
    block = p[(p.split != "test") & (p.kind == "block")][fin.columns]
    key = ["show", "ep", "start"]
    both = block[key].merge(fin[key])
    count = {"block_found": len(block), "finished_found": len(fin), "in_both": len(both)}
    test = {k: g[["Start", "Stop"]].to_numpy(float) / SR for k, g in c[c["SEP28k-E"] == "test"].groupby(["Show", "EpId"])}
    out = []
    for label, d in ((0, block), (1, fin)):
        d = d.merge(both, on=key, how="left", indicator=True)
        d = d[d._merge == "left_only"].drop(columns="_merge")
        touch = []
        for r in d.itertuples():
            t = test.get((r.show, r.ep))
            now = r.start + MOMENT
            touch.append(t is not None and bool(((t[:, 0] < now) & (t[:, 1] > now - SECONDS)).any()))
        d = d[~np.array(touch)]
        count[f"{'finished' if label else 'block'}_near_test_dropped"] = int(sum(touch))
        out.append(capped(d).assign(label=label))
    return pd.concat(out).reset_index(drop=True), count


def whisper():
    import torch
    from transformers import WhisperFeatureExtractor, WhisperModel
    torch.set_num_threads(4)
    mel = WhisperFeatureExtractor.from_pretrained("openai/whisper-tiny")
    enc = WhisperModel.from_pretrained("openai/whisper-tiny").encoder.eval()

    def embed(x):
        """At most 8 s of audio -> 768 numbers. Shorter input gets zeros in front."""
        f = mel(last_window(x), sampling_rate=SR, return_tensors="pt").input_features
        with torch.inference_mode():
            h = enc(f).last_hidden_state[0, :SECONDS * 50]   # 50 frames per second; the rest is padding
        return torch.cat([h.mean(0), h[-50:].mean(0)]).numpy()
    return embed


def extract(p):
    """Features at MOMENT, features of the silence alone (control) and Smart Turn's scores."""
    embed, st = whisper(), SmartTurn(threads=4)
    full, control, first, any_ = [], [], [], []
    for i, r in enumerate(p.itertuples()):
        with sf.SoundFile(str(AUDIO / r.show / f"{r.ep}.wav")) as f:
            def window(m):
                now = int((r.start + m) * SR)
                a = max(0, now - SECONDS * SR)
                f.seek(a)
                return f.read(now - a, dtype="float32")
            x = window(MOMENT)
            full.append(embed(x))
            control.append(embed(x[-int(MOMENT * SR):]))
            s = st([window(m) for m in MOMENTS if m < r.dur])
        first.append(s[0])
        any_.append(s.max())
        if i % 100 == 0:
            print(f"features {i}/{len(p)}", flush=True)
    return np.array(full), np.array(control), np.array(first), np.array(any_)


def out_of_fold(X, y, speakers):
    pred = np.zeros(len(y))
    for tr, te in folds(speakers):
        m = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=5000))
        g = GridSearchCV(m, {"logisticregression__C": CS}, cv=GroupKFold(5), scoring="roc_auc")
        g.fit(X[tr], y[tr], groups=speakers[tr])
        pred[te] = g.predict_proba(X[te])[:, 1]
    return pred


def bootstrap(y, scores, speakers, base, n=2000, seed=0):
    """AUC per system and gain over each name in `base`, as (value, low, high), resampling speakers."""
    _, who = np.unique(speakers, return_inverse=True)
    rng, k = np.random.default_rng(seed), who.max() + 1
    boot = []
    while len(boot) < n:
        w = np.bincount(rng.integers(0, k, k), minlength=k)[who]
        if len(np.unique(y[w > 0])) == 2:
            boot.append({s: roc_auc_score(y, v, sample_weight=w) for s, v in scores.items()})
    boot = pd.DataFrame(boot)
    point = {s: roc_auc_score(y, v) for s, v in scores.items()}

    def ci(v, b):
        return (v, *np.percentile(b, [2.5, 97.5]))
    auc = {s: ci(point[s], boot[s]) for s in scores}
    gain = {(s, b): ci(point[s] - point[b], boot[s] - boot[b]) for b in base for s in scores if s != b}
    return auc, gain


def main():
    import ctypes
    if os.name == "nt":
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        assert k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)   # below normal
    OUT.mkdir(parents=True, exist_ok=True)
    p, count = build_pauses()
    y, who = p.label.to_numpy(), p.speaker.to_numpy()
    print(count)
    for label, d in p.groupby("label"):
        print("class", label, "n", len(d), "speakers", d.speaker.nunique(), "max share",
              round(d.speaker.value_counts().iloc[0] / len(d), 3), "median dur", d.dur.median(),
              "splits", d.split.value_counts().to_dict())
    print("speakers total", p.speaker.nunique(), flush=True)
    X, C, st_first, st_any = extract(p)
    np.savez_compressed(OUT / "features.npz", full=X, control=C)
    scores = {"model": out_of_fold(X, y, who), "control_silence_only": out_of_fold(C, y, who),
              "smart_turn_0.2": st_first, "smart_turn_any": st_any, "silence_length": p.dur.to_numpy()}
    p.assign(**scores).to_csv(OUT / "scores.csv", index=False)
    auc, gain = bootstrap(y, scores, who, ("smart_turn_0.2", "silence_length", "smart_turn_any"))
    for s, v in auc.items():
        print("AUC %-22s %.3f [%.3f, %.3f]" % (s, *v))
    for (s, b), v in gain.items():
        if s == "model":
            print("GAIN model - %-16s %+.3f [%+.3f, %+.3f]" % (b, *v))
    print("PASS" if gain["model", "smart_turn_0.2"][1] > 0 else "FAIL", "(plan: gain over Smart Turn above zero)")
    for name, d in (("blocks scored most finished", p.assign(s=scores["model"])[y == 0].nlargest(5, "s")),
                    ("endings scored least finished", p.assign(s=scores["model"])[y == 1].nsmallest(5, "s"))):
        print(name)
        for r in d.itertuples():
            print(f"  {r.show}/{r.ep} at {r.start} s, dur {r.dur} s, score {r.s:.2f}")


if __name__ == "__main__":
    main()
