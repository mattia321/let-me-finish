"""Version B, final test: how often does each system end the turn during a block, and how long does it wait after an ending?

The rules are fixed in docs/decisions/2026-12-26-1201-mattia-scoring-rule.md. Run once per frozen label file.

  python -m lmf.final_test hash <labels.csv>                         checks the file and prints its SHA-256
  python -m lmf.final_test score <labels.csv> "<who rated>" [<second.csv>]   only if that hash is in a file in docs/decisions
  python -m lmf.final_test rehearse <labels.csv> "<who rated>" [<second.csv>]   same code on train/dev pauses; never a result
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest

from .check1 import score
from .earcheck import BLOCK, MOMENTS, kappa
from .paths import INTERIM

LABELS = BLOCK | {"natural_pause", "real_ending", "unusable"}
TIMERS = (0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0)   # seconds of silence
FALLBACKS = (1.0, 1.5, 2.0, 3.0, 5.0)               # Smart Turn: seconds of silence after which the turn ends anyway
ASK, SHIPPED, THRESHOLD = 0.2, 3.0, 0.5             # Pipecat's defaults (VAD_STOP_SECS, STOP_SECS, probability > 0.5)
IDS_SHA = "a2f8d7ef61229b9cf65730b9a88a54ef5f0f5bb27e1c5a70e696570d34d1c11b"
DECISIONS = Path(__file__).resolve().parents[2] / "docs" / "decisions"


def timer_cuts(d, t):
    return (d["dur"] >= t).to_numpy(float)


def smart_cuts(d, fallback=SHIPPED):
    """Asked once, 0.2 s into the silence. If it says "not finished", the turn ends after `fallback` seconds of silence."""
    return ((d["p0.2"] > THRESHOLD) | (d["dur"] >= fallback)).to_numpy(float)


def smart_delay(ends, fallback=SHIPPED):
    """Mean wait after a real ending. The median would hide every ending the model misses."""
    return float(np.where(ends["p0.2"] > THRESHOLD, ASK, fallback).mean())


def boot(d, x, n=5000):
    """95 % interval of a mean, resampling speakers."""
    g = pd.DataFrame(dict(s=d.speaker.to_numpy(), x=x)).groupby("s").x.agg(["sum", "size"]).to_numpy(float)
    s = g[np.random.default_rng(0).integers(0, len(g), (n, len(g)))].sum(1)
    return tuple(float(v) for v in np.percentile(s[:, 0] / s[:, 1], [2.5, 97.5]))


def interval(d, x):
    """The wider of the speaker interval and the exact one: resampling gives no width at 0 or 100 %."""
    lo, hi = boot(d, x)
    e = binomtest(int(x.sum()), len(x)).proportion_ci()
    return min(lo, e.low), max(hi, e.high)


def show(d, x):
    if not len(d):
        return "no pauses"
    lo, hi = interval(d, x)
    return f"{int(x.sum())}/{len(x)} = {x.mean():.0%} [{lo:.0%}, {hi:.0%}]"


def read(path, test):
    raw = Path(path).read_bytes()
    a = pd.read_csv(path)
    if not {"id", "label"} <= set(a.columns):
        raise SystemExit(f"{path}: expected columns id,label")
    a = a.dropna(subset=["label"])
    if a.id.duplicated().any() or not set(a.label) <= LABELS:
        raise SystemExit(f"{path}: double ids or unknown labels")
    if test:
        ids = (INTERIM / "test_candidate_ids.txt").read_bytes()
        if hashlib.sha256(ids).hexdigest() != IDS_SHA:
            raise SystemExit("the list of test candidates changed")
        if not set(a.id) <= set(ids.decode().split()):
            raise SystemExit("a label for a pause that is not in the frozen list")
    return a[["id", "label"]], hashlib.sha256(raw).hexdigest()


def pauses(labels, test):
    p = pd.read_csv(INTERIM / "pauses.csv")
    p["id"] = p["show"] + "_" + p["ep"].astype(str) + "_" + (p["start"] * 1000).round().astype(int).astype(str)
    d = labels.merge(p.drop_duplicates("id"), on="id", how="left", validate="1:1")
    if d.speaker.isna().any() or ((d.split == "test") != test).any():
        raise SystemExit("unknown pause, or a pause from the wrong split")
    return d


def report(d):
    """Markdown tables and the curve points for the demo page."""
    blocks, silent = d[d.label.isin(BLOCK)], d[d.label == "silent_block"]
    natural, ends = d[d.label == "natural_pause"], d[d.label == "real_ending"]
    if blocks.empty or ends.empty:
        raise SystemExit("needs at least one block and one real ending")
    out = [f"Labels: {d.label.value_counts().to_dict()}, {d.speaker.nunique()} speakers. "
           f"Blocks {len(blocks)} from {blocks.speaker.nunique()} speakers, endings {len(ends)} from {ends.speaker.nunique()}.",
           "", "| System | Mean delay after an ending | All blocks ended | Silent blocks ended | Natural pauses ended |",
           "|---|---|---|---|---|"]
    series = {"Silence timer": [], "Smart Turn v3.2": []}

    def row(system, name, delay, cuts, keep=False):
        out.append(f"| {name} | {delay:.2f} s | " + " | ".join(show(g, cuts(g)) for g in (blocks, silent, natural)) + " |")
        x = cuts(blocks)
        lo, hi = interval(blocks, x)
        # The page needs one point per delay. If the model misses no ending, all limits have the same delay: show the shipped one.
        if keep:
            series[system] = [q for q in series[system] if q["delay"] != round(delay, 4)]
        if not any(q["delay"] == round(delay, 4) for q in series[system]):
            series[system].append(dict(delay=round(delay, 4), rate=round(x.mean(), 4), low=round(min(lo, x.mean()), 4),
                                       high=round(max(hi, x.mean()), 4)))
    for t in TIMERS:
        row("Silence timer", f"Timer {t} s", t, lambda g, t=t: timer_cuts(g, t))
    for f in FALLBACKS:
        row("Smart Turn v3.2", f"Smart Turn, then {f} s" + (" (as shipped)" if f == SHIPPED else ""), smart_delay(ends, f),
            lambda g, f=f: smart_cuts(g, f), keep=f == SHIPPED)
    st, same = smart_cuts(blocks), smart_delay(ends)
    rec = (ends["p0.2"] > THRESHOLD).to_numpy(float)
    ever = (blocks[[c for c in MOMENTS if c in blocks]] > THRESHOLD).any(axis=1).to_numpy(float)
    out += ["", f"Smart Turn recognises the ending at 0.2 s: {show(ends, rec)}. Otherwise the reply comes after {SHIPPED} s.",
            f"Smart Turn asked repeatedly (no time limit), all blocks ended: {show(blocks, ever)}."]
    for name, t in (("0.7 s timer", 0.7), (f"timer with the same mean delay ({same:.2f} s)", same)):
        diff = timer_cuts(blocks, t) - st
        lo, hi = boot(blocks, diff)
        out.append(f"{name}: {show(blocks, timer_cuts(blocks, t))}; minus Smart Turn as shipped: "
                   f"{100 * diff.mean():+.0f} points [{100 * lo:+.0f}, {100 * hi:+.0f}].")
    head = next(q for q in series["Smart Turn v3.2"] if q["delay"] == round(same, 4))
    out += ["", f"The equal-delay interval does not include the uncertainty of the delay itself, which rests on {len(ends)} endings. "
            "Delays assume that nobody else speaks while the system waits."]
    detail = f"{int(st.sum())} of {len(st)} blocks ended, {blocks.speaker.nunique()} speakers; mean delay on {len(ends)} endings"
    return out, dict(series=[dict(name=n, points=sorted(q, key=lambda v: v["delay"])) for n, q in series.items()],
                     headline=dict(system="Smart Turn v3.2", delay=head["delay"], rate=head["rate"], detail=detail))


def agreement(a, b):
    m = a.merge(b, on="id", suffixes=("_1", "_2"))
    x, y = m.label_1.isin(BLOCK), m.label_2.isin(BLOCK)
    k = ["n/a" if v is None else f"{v:.2f}" for v in ((kappa(m.label_1, m.label_2), kappa(x, y)) if len(m) else (None, None))]
    return [f"Two raters, {len(m)} pauses both rated: same label {(m.label_1 == m.label_2).sum()} (kappa {k[0]}); "
            f"block or not {(x == y).sum()} (kappa {k[1]})."]


def main(mode, path, who=None, second=None):
    test = mode != "rehearse"
    labels, sha = read(path, test)
    if mode == "hash":
        print(f"{len(labels)} labels, {(labels.label == 'unusable').sum()} unusable\n{sha}")
        return
    if not who:
        raise SystemExit("say who rated the pauses; it is printed with every result")
    out = INTERIM / (f"final_test_{sha[:8]}" if test else "rehearsal")
    if test:
        if not any(sha in f.read_text(encoding="utf-8") for f in DECISIONS.glob("*.md")):
            raise SystemExit(f"write this hash into a file in docs/decisions first: {sha}")
        if out.exists():
            raise SystemExit(f"already scored once: {out}")
    # Everything that can fail on the input comes before the slow part, and nothing is written until all of it is ready.
    both = agreement(labels, read(second, test)[0]) if second else []
    use = set(labels.label)
    if not use & BLOCK or "real_ending" not in use:
        raise SystemExit("needs at least one block and one real ending")
    d = pd.DataFrame(score(pauses(labels[labels.label != "unusable"], test).to_dict("records")))
    lines, demo = report(d)
    lines = [f"Rated by: {who}", ""] + lines + [""] + both
    demo = dict(split="held-out" if test else "REHEARSAL, NOT A RESULT",
                source=f"Pauses rated by {who}; python -m lmf.final_test, labels SHA-256 {sha[:16]}, intervals over speakers", **demo)
    demo["ratingSource"] = "ai-rated" if who.startswith("AI") else "human-rated"     # the demo page needs this field
    demo = json.dumps(demo, indent=1)
    tmp = out.with_name(out.name + "_unfinished")
    for f in (out, tmp):
        if f.exists():
            shutil.rmtree(f)      # only a rehearsal or an unfinished run can exist here
    tmp.mkdir(parents=True)
    d.to_csv(tmp / "scores.csv", index=False)
    (tmp / "demo-results.json").write_text(demo, encoding="utf-8")
    (tmp / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    tmp.rename(out)
    print("\n".join(lines), f"\n\nwritten to {out}", sep="")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("hash", "score", "rehearse"):
        sys.exit(__doc__)
    main(*sys.argv[1:5])
