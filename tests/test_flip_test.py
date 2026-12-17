import numpy as np
import pandas as pd

from src.flip_test import card_scores, rank_slips


def test_rank_slips_are_a_permutation_per_game():
    p = np.array([[0.5, 0.3, 0.2], [0.2, 0.3, 0.5], [0.3, 0.4, 0.3]])
    r = rank_slips(p)
    picks = np.stack([r["favourite (1st choice)"], r["2nd choice"], r["3rd choice"]], 1)
    assert (np.sort(picks, 1) == [0, 1, 2]).all()
    assert list(r["favourite (1st choice)"]) == [0, 2, 1]


def test_oracle_flip_never_scores_below_favourites():
    rng = np.random.default_rng(0)
    p = rng.dirichlet([3, 3, 3], size=17)
    y = np.array([rng.choice(3, p=row) for row in p])
    g = pd.DataFrame({"card": 1, "pH": p[:, 0], "pD": p[:, 1], "pA": p[:, 2], "y": y})
    s = card_scores(g).iloc[0]
    assert s["oracle flip (knows which picks lose)"] >= s["favourite (1st choice)"]
    assert s["favourite (1st choice)"] + s["2nd choice"] + s["3rd choice"] == 17
