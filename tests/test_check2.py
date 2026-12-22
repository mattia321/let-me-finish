import numpy as np
import pandas as pd

from lmf.check2 import capped, changes, folds, nearest_gap


def test_folds_never_share_a_speaker_and_hold_out_every_pause_once():
    who = np.array([f"s{i % 23}" for i in range(400)])
    held = []
    for tr, te in folds(who):
        assert not set(who[tr]) & set(who[te])
        held += te.tolist()
    assert sorted(held) == list(range(400))


def test_cap_keeps_every_speaker_at_or_below_ten_percent():
    p = pd.DataFrame({"speaker": ["host"] * 500 + [f"g{i}" for i in range(20) for _ in range(5)]})
    assert capped(p).speaker.value_counts().iloc[0] <= 0.10 * len(capped(p))


def test_speaker_change_needs_neighbouring_clips():
    c = pd.DataFrame({"Start": [0, 48000, 800000], "Stop": [48000, 96000, 848000], "speaker": ["a", "b", "a"]})
    assert [(a["speaker"], b["speaker"]) for a, b in changes(c)] == [("a", "b")]


def test_nearest_gap_has_a_reach():
    assert nearest_gap([(1, 2), (5, 6)], 4.8) == (5, 6)
    assert nearest_gap([(1, 2)], 4.0) is None
