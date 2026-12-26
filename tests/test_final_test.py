import numpy as np
import pandas as pd
import pytest

from lmf.demo_clip import decide, join, outcome
from lmf.endings import changes
from lmf.final_test import agreement, interval, report, smart_cuts, smart_delay, timer_cuts


def frame():
    return pd.DataFrame([
        dict(speaker="a", label="silent_block", dur=0.5, **{"p0.2": 0.1}),
        dict(speaker="a", label="audible_block", dur=0.9, **{"p0.2": 0.9}),
        dict(speaker="b", label="silent_block", dur=3.5, **{"p0.2": 0.1}),
        dict(speaker="b", label="natural_pause", dur=0.8, **{"p0.2": 0.2}),
        dict(speaker="c", label="real_ending", dur=0.8, **{"p0.2": 0.8}),
        dict(speaker="d", label="real_ending", dur=0.4, **{"p0.2": 0.3})])


def test_timer_and_smart_turn_rules():
    d = frame()
    assert timer_cuts(d, 0.7).tolist() == [0, 1, 1, 1, 1, 0]
    # The model ends pause 2 itself; pause 3 runs into the 3 s limit.
    assert smart_cuts(d).tolist() == [0, 1, 1, 0, 1, 0]
    assert smart_cuts(d, 5.0).tolist() == [0, 1, 0, 0, 1, 0]
    assert smart_delay(d[d.label == "real_ending"]) == pytest.approx((0.2 + 3.0) / 2)


def test_interval_has_width_at_zero():
    d = pd.DataFrame(dict(speaker=list("abcdefghij")))
    lo, hi = interval(d, np.zeros(10))
    assert lo == 0 and 0.25 < hi < 0.35


def test_report_fits_the_demo_page():
    _, demo = report(frame())
    for s in demo["series"]:
        delays = [p["delay"] for p in s["points"]]
        assert delays == sorted(set(delays))
        assert all(0 <= p["low"] <= p["rate"] <= p["high"] <= 1 for p in s["points"])
    assert demo["headline"]["delay"] == pytest.approx(1.6) and demo["headline"]["rate"] == pytest.approx(2 / 3, abs=1e-3)


def test_demo_clip_decisions():
    speech = join([(0.0, 0.5), (0.6, 1.0), (3.0, 4.0)])
    assert speech == [[0.0, 1.0], [3.0, 4.0]]
    timer, smart, scores = decide(speech, 8.0, lambda t: 0.9 if t > 4 else 0.1)
    assert timer == pytest.approx(1.7) and outcome(timer, speech) == "cut"
    assert smart == pytest.approx(4.2) and outcome(smart, speech) == "done" and len(scores) == 2
    assert decide(speech, 8.0, lambda t: 0.1)[1] == pytest.approx(7.0)      # the 3 s limit
    assert decide(speech, 5.0, lambda t: 0.1)[1] is None


def test_endings_need_two_people_with_real_turns():
    turns = [(0, 3, "a"), (3.2, 5, "a"), (6, 6.5, "b"), (7, 12, "a"), (13, 18, "b")]
    assert changes(turns) == [(12, 13)]      # "b" at 6 s is only a short "mm-hm"


def test_headline_when_no_ending_is_missed():
    d = frame()
    d.loc[d.label == "real_ending", "p0.2"] = 0.9        # every limit now has the same delay, 0.2 s
    d.loc[2, "dur"] = 1.8                                # ended by the 1 s limit, not by the shipped 3 s limit
    _, demo = report(d)
    assert [p["delay"] for p in demo["series"][1]["points"]] == [0.2]
    assert demo["headline"]["rate"] == pytest.approx(1 / 3, abs=1e-3)


def test_agreement_without_any_block():
    a = pd.DataFrame(dict(id=["1", "2"], label=["natural_pause"] * 2))
    assert "n/a" in agreement(a, a)[0]
    assert "0 pauses" in agreement(a, a.assign(id=["3", "4"]))[0]
