import pandas as pd
from evidence_check import CHANNELS, combined, needed


def row(score, **kw):
    return {**{c: 0 for c in CHANNELS}, **kw, "combined_score": score}


def test_real_line_from_the_yeast_file():
    # 4932.Q0010 4932.YMR207C 45 0 0 95 0 245 99 333
    assert abs(combined([[45, 0, 0, 95, 0, 245, 99]])[0] - 333) <= 2


def test_one_score_alone_stays_the_same():
    assert abs(combined([[0, 0, 0, 0, 800, 0, 0]])[0] - 800) <= 1


def test_link_resting_on_text_mining_is_named():
    d = needed(pd.DataFrame([row(850, textmining=850), row(960, experimental=800, textmining=800)]))
    assert list(d.needs_textmining) == [True, False]
    assert not d.needs_experimental.any()


def test_links_under_the_threshold_are_left_out():
    assert len(needed(pd.DataFrame([row(500, experimental=500)]))) == 0
