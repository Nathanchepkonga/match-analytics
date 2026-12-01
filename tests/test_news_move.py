import numpy as np
import pandas as pd

from src.news_move import information_in_the_move, log_loss, reaction_test


def _frame(n=4000, seed=0, informative=True):
    rng = np.random.default_rng(seed)
    close = rng.dirichlet([4, 3, 4], n)
    noise = rng.normal(0, 0.03, (n, 3)) if informative else 0
    opn = np.clip(close + noise, 0.02, None)
    opn /= opn.sum(1, keepdims=True)
    u = rng.random(n)
    res = np.where(u < close[:, 0], "H", np.where(u < close[:, 0] + close[:, 1], "D", "A"))
    return pd.DataFrame({"res": res, "oH": opn[:, 0], "oD": opn[:, 1], "oA": opn[:, 2],
                         "cH": close[:, 0], "cD": close[:, 1], "cA": close[:, 2]})


def test_log_loss_perfect_vs_uniform():
    res = pd.Series(["H", "D", "A"])
    assert log_loss(np.eye(3), res) < 1e-6
    assert abs(log_loss(np.full((3, 3), 1 / 3), res) - np.log(3)) < 1e-9


def test_closing_beats_noisy_opening_when_closing_is_truth():
    out = information_in_the_move(_frame())
    assert out["close_gain_x1e4"] > 0


def test_efficient_closing_shows_no_reaction_gap():
    t = reaction_test(_frame(n=40000, seed=2), "H")
    assert len(t) > 0
    assert (t["z"].abs() < 4).all()
