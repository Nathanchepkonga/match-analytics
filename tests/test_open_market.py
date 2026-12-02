import numpy as np

from src.open_market import calibrated_markets, devig, implied, markets, score_matrix


def test_implied_rates_reproduce_the_1x2():
    p = devig([2.0, 3.4, 3.8])
    r = implied(p).iloc[0]
    m = score_matrix(r.lh, r.la)
    i, j = np.indices(m.shape)
    assert abs(m[i > j].sum() - p[0]) < 0.02
    assert abs(m[i < j].sum() - p[2]) < 0.02


def test_markets_are_consistent():
    m = markets([1.8, 3.6, 4.5])
    assert abs(m["btts yes"] + m["btts no"] - 1) < 1e-9
    assert abs(m["over 2.5"] + m["under 2.5"] - 1) < 0.01
    assert m["over 1.5"] > m["over 2.5"] > m["over 3.5"]
    assert abs(m["double 1X"] + m["fair 2"] - 1) < 1e-9


def test_calibrated_markets_keep_ordering_and_price_chances():
    c = calibrated_markets([1.31, 6.0, 10.0])
    assert c["over 1.5"] > c["over 2.5"] > c["over 3.5"]
    assert abs(c["double 1X"] - (c["fair 1"] + c["fair X"])) < 1e-9
    assert c["_goals"] > 2.5            # a 1.31 favourite should imply a high-scoring game
