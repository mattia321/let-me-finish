"""Exploratory follow-up to check 2: why is the silence-only control above chance?

The list of tests is in docs/experiments/2026-12-22-2215-mattia-check2-control.md and was committed before the first run.
Needs interim/check2/scores.csv and features.npz from lmf.check2.

  python -m lmf.check2_control
"""
from . import check2   # sets CPU and thread limits before numpy and torch load

import os
import re

import numpy as np
import pandas as pd
import soundfile as sf
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from .check2 import CS, OUT, bootstrap, folds, out_of_fold, whisper
from .paths import AUDIO, LABELS, LIVE_SHOWS, SR
from .pauses import gaps, speech_segments

WINDOWS = ((0.0, 0.2), (0.1, 0.3), (0.2, 0.4))
TARGET_DB = -30.0


def db(x):
    return 10 * np.log10(np.mean(np.square(x, dtype=np.float64)) + 1e-12)


def bands(x, n=8):
    """Log energy of n bands, spaced logarithmically from 60 Hz to 8 kHz, relative to the total."""
    power = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / SR)
    edges = np.geomspace(60, 8001, n + 1)
    e = np.array([power[(f >= lo) & (f < hi)].sum() for lo, hi in zip(edges, edges[1:])])
    return 10 * np.log10(e + 1e-12) - 10 * np.log10(e.sum() + 1e-12)


def scaled(x):
    return (x * 10 ** ((TARGET_DB - db(x)) / 20)).astype(np.float32)


def speech_before(x):
    """Seconds of speech at the end of x, joining silences shorter than 0.3 s."""
    s = speech_segments(x)
    if not s:
        return 0.0
    long = gaps(s, 0.3)
    return s[-1][1] - (long[-1][1] if long else s[0][0])


def simple_numbers(p):
    """Numbers per pause, and features of every control window."""
    import torch
    clips = pd.read_csv(LABELS / "SEP-28k-Extended_clips.csv", skipinitialspace=True)
    clips = {k: g[["Start", "Stop"]].to_numpy(float) / SR
             for k, g in clips[clips.Show.isin(LIVE_SHOWS)].groupby(["Show", "EpId"])}
    eps = pd.read_csv(LABELS / "SEP-28k-Extended_episodes.csv", skipinitialspace=True)
    year = {}
    for r in eps.itertuples():
        m = re.search(r"/(20[012]\d)[/_-]", str(r.url))
        year[str(r.Show).strip(), int(r.EpId)] = int(m.group(1)) if m else 0   # 0: not in the URL
    embed = whisper()
    torch.set_num_threads(4)   # the voice detector sets 1
    rows, feats = [], {(w, s): np.full((len(p), 768), np.nan, np.float32) for w in WINDOWS for s in (False, True)}
    for i, r in enumerate(p.itertuples()):
        with sf.SoundFile(str(AUDIO / r.show / f"{r.ep}.wav")) as f:
            now = int(r.start * SR)
            a = max(0, now - 8 * SR)
            f.seek(a)
            x = f.read(now - a + int(0.4 * SR), dtype="float32")
        before, after = x[:now - a], x[now - a:]
        sil = after[:int(0.2 * SR)]
        seen = x[:now - a + int(0.2 * SR)][-8 * SR:]   # the input of check 2
        frames = seen[:len(seen) // 320 * 320].reshape(-1, 320)
        level = np.array([db(fr) for fr in frames if np.any(fr)])
        c = clips[r.show, r.ep]
        inside = c[(c[:, 0] <= r.start) & (c[:, 1] > r.start)]
        rows.append(dict(
            loudness=db(sil), noise_floor=np.percentile(level, 5), year=year[r.show, r.ep],
            edge_distance=np.abs(c - r.start).min(),
            clip_position=(r.start - inside[:, 0].max()) / 3 if len(inside) else -1.0,
            speech_before=speech_before(before), **{f"band{j}": v for j, v in enumerate(bands(sil))}))
        torch.set_num_threads(4)
        for w0, w1 in WINDOWS:
            seg = after[int(w0 * SR):int(w1 * SR)]
            if r.dur >= w1:
                feats[(w0, w1), False][i] = embed(seg)
                feats[(w0, w1), True][i] = embed(scaled(seg))
        if i % 100 == 0:
            print(f"pause {i}/{len(p)}", flush=True)
    return pd.DataFrame(rows), feats


def fit(X, y, who, episode=None):
    """check2.out_of_fold; with `episode`, training also drops every episode seen in the held-out fold."""
    if episode is None:
        return out_of_fold(X, y, who)
    pred = np.zeros(len(y))
    for tr, te in folds(who):
        tr = tr[~np.isin(episode[tr], episode[te])]
        m = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=5000))
        g = GridSearchCV(m, {"logisticregression__C": CS}, cv=GroupKFold(5), scoring="roc_auc")
        g.fit(X[tr], y[tr], groups=who[tr])
        pred[te] = g.predict_proba(X[te])[:, 1]
    return pred


def show(title, y, scores, who, base=()):
    auc, gain = bootstrap(y, scores, who, base)
    print(f"\n{title} (n={len(y)}, block {int((y == 0).sum())}, finished {int((y == 1).sum())})")
    for s, v in auc.items():
        print("  %-24s %.3f [%.3f, %.3f]" % (s, *v))
    for (s, b), v in gain.items():
        if s == "model" or s.startswith("length+"):
            print("  %s minus %-20s %+.3f [%+.3f, %+.3f]" % (s, b, *v))


def within_strata(y, score, stratum):
    total = pairs = 0
    for k in np.unique(stratum):
        i = stratum == k
        n = (y[i] == 0).sum() * (y[i] == 1).sum()
        if n:
            total += n * roc_auc_score(y[i], score[i])
            pairs += n
    return total / pairs, int(pairs)


def matched_pairs(p, floor, caliper=1.0, seed=0):
    rng, used, out = np.random.default_rng(seed), set(), []
    y, showname = p.label.to_numpy(), p["show"].to_numpy()
    for i in rng.permutation(np.flatnonzero(y == 1)):
        c = [j for j in np.flatnonzero((y == 0) & (showname == showname[i]))
             if j not in used and abs(floor[j] - floor[i]) <= caliper]
        if c:
            j = min(c, key=lambda k: abs(floor[k] - floor[i]))
            used.add(j)
            out.append((j, i))
    return np.array(out)


def pair_report(pairs, scores, who, n=2000, seed=0):
    b, f = pairs[:, 0], pairs[:, 1]
    ids = {s: i for i, s in enumerate(np.unique(who))}
    wi = np.array([ids[s] for s in who])
    rng = np.random.default_rng(seed)
    w = np.array([np.bincount(rng.integers(0, len(ids), len(ids)), minlength=len(ids)) for _ in range(n)])
    w = w[:, wi[b]] * w[:, wi[f]]
    w = w[w.sum(1) > 0]
    win = {s: (v[f] > v[b]) + 0.5 * (v[f] == v[b]) for s, v in scores.items()}
    boot = {s: w @ x / w.sum(1) for s, x in win.items()}
    print(f"\n4. matched pairs: {len(pairs)}")
    for s in scores:
        print("  %-24s %.3f [%.3f, %.3f]" % (s, win[s].mean(), *np.percentile(boot[s], [2.5, 97.5])))
    for s in scores:
        if s != "model":
            d = boot["model"] - boot[s]
            print("  model minus %-20s %+.3f [%+.3f, %+.3f]" % (s, win["model"].mean() - win[s].mean(),
                                                           *np.percentile(d, [2.5, 97.5])))


def main():
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        assert k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)
    p = pd.read_csv(OUT / "scores.csv")
    old = np.load(OUT / "features.npz")
    y, who = p.label.to_numpy(), p.speaker.to_numpy()
    episode = (p["show"] + "/" + p["ep"].astype(str)).to_numpy()
    control = p.control_silence_only.to_numpy()

    # 6. ear-check list, random and blind to scores (no class column, so the listener does not see it)
    pick = pd.concat([d.sample(20, random_state=0) for _, d in p.groupby("label")]).sample(frac=1, random_state=0)
    pick = pick[["show", "ep", "start", "end"]].assign(verdict="")
    pick.insert(0, "id", pick["show"] + "_" + pick.ep.astype(str) + "_" + (pick.start * 1000).round().astype(int).astype(str))
    pick.to_csv(OUT / "earcheck40.csv", index=False)

    nums, feats = simple_numbers(p)
    nums.assign(label=y).to_csv(OUT / "control_numbers.csv", index=False)
    np.savez_compressed(OUT / "control_windows.npz", **{f"{w0}_{int(s)}": v for ((w0, _), s), v in feats.items()})

    # 1. simple numbers
    showd = pd.get_dummies(p["show"]).to_numpy(float)
    yeard = pd.get_dummies(nums.year).to_numpy(float)
    band = nums[[f"band{j}" for j in range(8)]].to_numpy()
    groups = {"loudness": nums[["loudness"]].to_numpy(), "spectrum": band, "noise_floor": nums[["noise_floor"]].to_numpy(),
              "show": showd, "year": yeard, "edge_distance": nums[["edge_distance"]].to_numpy(),
              "clip_position": nums[["clip_position"]].to_numpy(), "speech_before": nums[["speech_before"]].to_numpy()}
    groups["all_together"] = np.hstack(list(groups.values()))
    print("year missing in", int((nums.year == 0).sum()), "pauses; years", nums.year.value_counts().to_dict())
    preds = {s: fit(X, y, who) for s, X in groups.items()}
    show("1. simple numbers alone", y, preds, who)
    for label in (0, 1):
        print("  median, class", label, nums[y == label][["loudness", "noise_floor", "edge_distance",
              "clip_position", "speech_before"]].median().round(3).to_dict())
    print("  control AUC inside strata (0.610 unstratified) and rank correlation with the control's score")
    strata = {"show": p["show"].to_numpy(), "year": nums.year.to_numpy()}
    for s in ("loudness", "noise_floor", "edge_distance", "clip_position", "speech_before"):
        strata[s] = pd.qcut(nums[s], 5, labels=False, duplicates="drop").to_numpy()
    for s in ("spectrum", "all_together"):   # several numbers: quintiles of their out-of-fold score
        strata[s] = pd.qcut(preds[s], 5, labels=False, duplicates="drop")
    for s, k in strata.items():
        auc, n = within_strata(y, control, k)
        rho = pd.Series(preds[s]).rank().corr(pd.Series(control).rank())
        print("    %-16s %.3f (pairs %d)  rho %+.2f" % (s, auc, n, rho))

    # 2. window and loudness
    for need, windows in ((0.3, WINDOWS[:2]), (0.4, WINDOWS)):
        i = p.dur.to_numpy() >= need
        sc = {}
        for w in windows:
            for s in (False, True):
                sc[f"{w[0]}-{w[1]}{' scaled' if s else ''}"] = fit(feats[w, s][i], y[i], who[i])
        show(f"2. control window, pauses of at least {need} s", y[i], sc, who[i])

    # 3. folds by episode and speaker
    length = np.log(p.dur.to_numpy())[:, None]
    sc = {"model": fit(old["full"], y, who, episode), "control_silence_only": fit(old["control"], y, who, episode),
          "smart_turn_0.2": p["smart_turn_0.2"].to_numpy(), "silence_length": p.dur.to_numpy(),
          "silence_length_fitted": fit(length, y, who, episode)}
    left = [1 - np.isin(episode[tr], episode[te]).mean() for tr, te in folds(who)]
    print("\n3. share of training pauses left per fold", np.round(left, 2).tolist())
    show("3. folds by episode and speaker", y, sc, who, ("control_silence_only", "smart_turn_0.2", "silence_length",
                                                        "silence_length_fitted"))

    # 4. matched pairs
    pairs = matched_pairs(p, nums.noise_floor.to_numpy())
    pair_report(pairs, {s: p[s].to_numpy() for s in ("model", "smart_turn_0.2", "silence_length",
                                                     "control_silence_only")}, who)

    # 5. silence length alone against length plus model score, nested
    X = old["full"]
    alone, both = np.zeros(len(y)), np.zeros(len(y))
    for tr, te in folds(who):
        inner = np.zeros(len(tr))
        for a, b in folds(who[tr]):
            inner[b] = _predict(X[tr][a], y[tr][a], who[tr][a], X[tr][b])
        outer = _predict(X[tr], y[tr], who[tr], X[te])
        for out, cols_tr, cols_te in ((alone, length[tr], length[te]),
                                      (both, np.c_[length[tr], _logit(inner)], np.c_[length[te], _logit(outer)])):
            out[te] = _predict(cols_tr, y[tr], who[tr], cols_te)
        print("  stacking fold done", flush=True)
    show("5. does the model add to silence length", y, {"length": alone, "length+model": both,
                                                       "silence_length_raw": p.dur.to_numpy()},
         who, ("length", "silence_length_raw"))


def _logit(q):
    q = np.clip(q, 1e-6, 1 - 1e-6)
    return np.log(q / (1 - q))


def _predict(X, y, who, X_new):
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=5000))
    g = GridSearchCV(m, {"logisticregression__C": CS}, cv=GroupKFold(5), scoring="roc_auc")
    return g.fit(X, y, groups=who).predict_proba(X_new)[:, 1]


if __name__ == "__main__":
    main()
