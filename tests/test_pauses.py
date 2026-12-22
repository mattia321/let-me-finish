import numpy as np

from lmf.pauses import cap_share, gaps, in_clip, merge
from lmf.smart_turn import last_window


def test_gaps_need_speech_on_both_sides_and_minimum_length():
    assert gaps([(0, 1), (1.2, 2), (3, 4)]) == [(2, 3)]
    assert gaps([(0, 1)]) == []
    assert gaps([]) == []


def test_pause_must_overlap_the_labelled_clip():
    assert in_clip((2.5, 5), (0, 3))
    assert not in_clip((2.9, 5), (0, 3))
    assert not in_clip((4, 5), (0, 3))


def test_cap_share_limits_a_dominant_speaker():
    n = cap_share([1000] + [10] * 20, 0.10)
    assert sum(min(c, int(0.10 * n)) for c in [1000] + [10] * 20) == n
    assert 200 < n < 230
    assert cap_share([5] * 20, 0.10) == 100
    assert cap_share([], 0.10) == 0


def test_last_window_keeps_the_end_and_pads_in_front():
    x = np.arange(1, 11, dtype=np.float32)
    assert last_window(x, 1, 4).tolist() == [7, 8, 9, 10]
    assert last_window(x[:2], 1, 4).tolist() == [0, 0, 1, 2]


def test_merge_joins_overlapping_windows():
    assert merge([(5, 8), (0, 3), (2, 4)]) == [[0, 4], [5, 8]]
