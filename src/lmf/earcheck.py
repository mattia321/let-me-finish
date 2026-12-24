"""Compare a person's ear-check labels with an AI's, and show the baselines per label.

  python -m lmf.earcheck <person.csv> <ai.csv> <final.csv>

All with columns id,label. The AI file must not contain the person's answers. The baselines use the final file.
"""
import sys

import pandas as pd
from scipy.stats import binomtest

from .check1 import score
from .paths import INTERIM

BLOCK = {"silent_block", "audible_block"}
MOMENTS = ["p0.2", "p0.4", "p0.7", "p1.0", "p1.5", "p2.5"]


def kappa(a, b):
    """Agreement beyond chance (Cohen): 0 is chance, 1 is perfect. None if chance alone gives full agreement."""
    a, b = pd.Series(list(a)), pd.Series(list(b))
    by_chance = sum((a == k).mean() * (b == k).mean() for k in set(a) | set(b))
    return None if by_chance == 1 else ((a == b).mean() - by_chance) / (1 - by_chance)


def with_scores(labels):
    p = pd.read_csv(INTERIM / "pauses.csv")
    p["id"] = p["show"] + "_" + p["ep"].astype(str) + "_" + (p["start"] * 1000).round().astype(int).astype(str)
    d = labels.merge(p.drop_duplicates("id"), on="id", how="left", validate="1:1")
    if d.speaker.isna().any() or (d.split == "test").any():
        raise SystemExit("unknown pause, or a test speaker: not scored")
    return pd.DataFrame(score(d.to_dict("records")))


def rate(hit):
    """Count with an exact 95 % interval. Resampling speakers would give a width of zero for 0 of n."""
    k, n = int(hit.sum()), len(hit)
    c = binomtest(k, n).proportion_ci()
    return f"{k}/{n} = {k / n:.0%} [{c.low:.0%}, {c.high:.0%}]"


def baselines(d):
    once, ever = d["p0.2"] > 0.5, (d[[c for c in MOMENTS if c in d]] > 0.5).any(axis=1)
    print("\nPauses each baseline would end, by label")
    for name, w in [(k, d.label == k) for k in sorted(d.label.unique())] + [
            ("all blocks", d.label.isin(BLOCK)), ("not a block", ~d.label.isin(BLOCK)), ("all", d.label.notna())]:
        g = d[w]
        print(f"{name:14} speakers {g.speaker.nunique():2}, median {g.dur.median():.2f} s | 0.7 s timer {rate(g.dur >= 0.7)}"
              f" | Smart Turn at 0.2 s {rate(once[w])} | at any moment {rate(ever[w])}")


def main(person, ai, final):
    a, b, final = (pd.read_csv(f).drop_duplicates("id")[["id", "label"]] for f in (person, ai, final))
    m = a.merge(b, on="id", suffixes=("_person", "_ai"))
    print(f"person {len(a)}, ai {len(b)}, both {len(m)}")
    print(pd.crosstab(m.label_person, m.label_ai).to_string())
    pb, ab = m.label_person.isin(BLOCK), m.label_ai.isin(BLOCK)
    print(f"\nsame label {(m.label_person == m.label_ai).sum()}/{len(m)}, kappa {kappa(m.label_person, m.label_ai):.2f}")
    print(f"same block / not block {(pb == ab).sum()}/{len(m)}, kappa {kappa(pb, ab):.2f}")
    print(f"person block, ai not {(pb & ~ab).sum()}; ai block, person not {(ab & ~pb).sum()}")
    both = m[pb & ab]
    print(f"both say block {len(both)}, same kind of block {(both.label_person == both.label_ai).sum()}")
    baselines(with_scores(final))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
