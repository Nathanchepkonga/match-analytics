import numpy as np
import pandas as pd

from src.match_context import add_context, prepare, test_signals as run_signal_tests


def _league(n_teams=6, seed=0):
    rng = np.random.default_rng(seed)
    teams = [f"T{i}" for i in range(n_teams)]
    rows, day = [], pd.Timestamp("2024-08-10")
    for rnd in range(2 * (n_teams - 1)):
        order = teams[rnd % n_teams:] + teams[:rnd % n_teams]
        for k in range(n_teams // 2):
            h, a = order[k], order[-1 - k]
            if rnd % 2:
                h, a = a, h
            rows.append(dict(league="X", season="2425", date=day, home=h, away=a,
                             hg=int(rng.poisson(1.4)), ag=int(rng.poisson(1.1))))
        day += pd.Timedelta(days=7)
    return pd.DataFrame(rows)


def test_context_columns_and_rest():
    d = add_context(_league())
    assert {"h_rest", "a_rest", "h_stakes", "a_stakes", "stakes_sum", "mood_diff"} <= set(d.columns)
    assert (d["h_rest"].dropna() == 7).all()           # weekly fixtures
    assert d[["h_stakes", "a_stakes"]].stack().between(0, 1).all()


def test_no_peeking_stakes_use_only_earlier_games():
    base = _league()
    a = add_context(base)
    changed = base.copy()
    changed.loc[changed.index[-1], ["hg", "ag"]] = [9, 0]     # rewrite the very last result
    b = add_context(changed)
    cols = ["h_stakes", "a_stakes", "h_last5", "a_last5", "h_loss_streak"]
    pd.testing.assert_frame_equal(a[cols].iloc[:-3], b[cols].iloc[:-3])


def test_loss_streak_counts_prior_defeats():
    rows = [dict(league="X", season="2425", date=pd.Timestamp("2024-08-01") + pd.Timedelta(days=7 * i),
                 home="A" if i % 2 == 0 else "B", away="B" if i % 2 == 0 else "A", hg=0 if i % 2 == 0 else 1,
                 ag=1 if i % 2 == 0 else 0) for i in range(8)]
    d = add_context(pd.DataFrame(rows).assign(season="2425"))
    assert d["a_loss_streak"].max() >= 1 or d["h_loss_streak"].max() >= 1


def test_signal_test_runs_on_random_noise():
    rng = np.random.default_rng(1)
    n = 6000
    p = rng.dirichlet([3, 2, 3], n)
    d = pd.DataFrame({
        "date": pd.date_range("2019-08-01", periods=n, freq="9h"),
        "pH": p[:, 0], "pD": p[:, 1], "pA": p[:, 2],
        "hg": 0, "ag": 0,
        "rest_diff": rng.normal(size=n), "min_rest": rng.normal(size=n), "stakes_sum": rng.normal(size=n),
        "any_dead": rng.integers(0, 2, n), "max_loss_streak": rng.integers(0, 5, n),
        "stakes_diff": rng.normal(size=n), "mood_diff": rng.normal(size=n), "cong_diff": rng.normal(size=n)})
    res = rng.random(n)
    d["hg"] = np.where(res < p[:, 0], 2, np.where(res < p[:, 0] + p[:, 1], 1, 0))
    d["ag"] = np.where(res < p[:, 0], 0, 1)
    out = run_signal_tests(prepare(d), balanced_only=False)
    assert len(out) == 8
    assert (out["z"].abs() < 4).all()                          # noise should not look significant
