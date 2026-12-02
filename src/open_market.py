"""Open-market games: what the 1X2 price implies for goals, both-teams-to-score, double chance, handicaps.

An open-market card lets you pick any market in each game, but we usually see only the 1X2 price. A
Poisson goals model with two rates (home, away) is fitted so its win/draw/loss chances match the
margin-removed 1X2 price; every other market follows from the scoreline grid. Those chances are NOT bookmaker
prices: compare them with the price actually offered (fair odds = 1 / chance) before taking a market.

How well it works is checked on history (python -m src.open_market): predicted over 2.5 and both-teams-to-score
against what happened and against the bookmakers' own over/under 2.5 price, then recalibrated.
"""
import glob
import os
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import poisson

DATA_DIR = Path(__file__).parent.parent / "data" / "football_data"
MAXG = 11
_STEP = 0.02
_LAM = np.arange(0.15, 4.5, _STEP)


def devig(odds) -> np.ndarray:
    inv = 1 / np.asarray(odds, dtype=float)
    return inv / inv.sum(axis=-1, keepdims=True)


def score_matrix(lh: float, la: float) -> np.ndarray:
    return np.outer(poisson.pmf(np.arange(MAXG), lh), poisson.pmf(np.arange(MAXG), la))


def _summaries(m: np.ndarray) -> dict:
    i, j = np.indices(m.shape)
    tot = i + j
    return {"pH": m[i > j].sum(), "pD": m[i == j].sum(), "pA": m[i < j].sum(),
            "o05": m[tot > 0.5].sum(), "o15": m[tot > 1.5].sum(), "o25": m[tot > 2.5].sum(),
            "o35": m[tot > 3.5].sum(), "btts": m[(i > 0) & (j > 0)].sum()}


def _grid():
    lh, la = np.meshgrid(_LAM, _LAM, indexing="ij")
    lh, la = lh.ravel(), la.ravel()
    ph, pa = poisson.pmf(np.arange(MAXG)[:, None], lh), poisson.pmf(np.arange(MAXG)[:, None], la)   # (G, N)
    i, j = np.indices((MAXG, MAXG))
    m = ph[:, None, :] * pa[None, :, :]                                                            # (G, G, N)
    tot = (i + j)[:, :, None]
    out = {"lh": lh, "la": la,
           "pH": m[(i > j)].sum(0), "pD": m[(i == j)].sum(0), "pA": m[(i < j)].sum(0),
           "o25": (m * (tot > 2.5)).sum((0, 1)), "o15": (m * (tot > 1.5)).sum((0, 1)),
           "o35": (m * (tot > 3.5)).sum((0, 1)), "btts": (m * ((i > 0) & (j > 0))[:, :, None]).sum((0, 1))}
    return out


_G = None
_T = None


def implied(p: np.ndarray) -> pd.DataFrame:
    """For rows of margin-removed (pH, pD, pA): the home and away goal rates that reproduce them,
    and the model's over/under and both-teams-to-score chances."""
    global _G, _T
    if _G is None:
        _G = _grid()
        _T = cKDTree(np.column_stack([_G["pH"], _G["pA"]]))
    p = np.atleast_2d(p)
    _, k = _T.query(p[:, [0, 2]])
    return pd.DataFrame({c: _G[c][k] for c in ["lh", "la", "o15", "o25", "o35", "btts"]})


def markets(odds, home: str = "Home", away: str = "Away") -> dict:
    """Every market the scoreline grid gives, for one game's 1X2 prices."""
    p = devig(odds)
    r = implied(p).iloc[0]
    m = score_matrix(r.lh, r.la)
    i, j = np.indices(m.shape)
    tot, diff = i + j, i - j
    ph, pd_, pa = p
    out = {
        "fair 1": ph, "fair X": pd_, "fair 2": pa,
        "double 1X": ph + pd_, "double X2": pd_ + pa, "double 12": ph + pa,
        "draw no bet 1": ph / (ph + pa), "draw no bet 2": pa / (ph + pa),
        "over 0.5": m[tot > 0.5].sum(), "over 1.5": m[tot > 1.5].sum(), "over 2.5": m[tot > 2.5].sum(),
        "over 3.5": m[tot > 3.5].sum(), "under 1.5": m[tot < 1.5].sum(), "under 2.5": m[tot < 2.5].sum(),
        "under 3.5": m[tot < 3.5].sum(),
        "btts yes": m[(i > 0) & (j > 0)].sum(), "btts no": m[(i == 0) | (j == 0)].sum(),
        "home clean sheet": m[j == 0].sum(), "away clean sheet": m[i == 0].sum(),
        "home -1 (win by 2+)": m[diff >= 2].sum(), "away -1 (win by 2+)": m[diff <= -2].sum(),
        "home +1 (not lose by 2+)": m[diff > -2].sum(), "away +1 (not lose by 2+)": m[diff < 2].sum(),
        "home to score": m[i > 0].sum(), "away to score": m[j > 0].sum(),
    }
    top = np.dstack(np.unravel_index(np.argsort(-m.ravel())[:3], m.shape))[0]
    out["_lh"], out["_la"] = r.lh, r.la
    out["_scores"] = [(int(a), int(b), float(m[a, b])) for a, b in top]
    return out


# Recalibration fitted on matches from July 2023 on (recent seasons have more goals): the plain model sees too few.
RECAL = {"over 2.5": (np.float64(0.2942), np.float64(0.9336)), "btts yes": (np.float64(0.2783), np.float64(0.9019))}


def _recal(name: str, p: float) -> float:
    a, b = RECAL[name]
    return float(1 / (1 + np.exp(-(a + b * np.log(p / (1 - p))))))


def calibrated_markets(odds) -> dict:
    """markets() with the goal rates scaled so over 2.5 matches the recalibrated chance; double chance and
    draw-no-bet stay exactly as priced in the 1X2."""
    from scipy.optimize import brentq
    base = markets(odds)
    target = _recal("over 2.5", base["over 2.5"])
    lh, la = base["_lh"], base["_la"]

    def over(k):
        m = score_matrix(lh * k, la * k)
        i, j = np.indices(m.shape)
        return m[(i + j) > 2.5].sum() - target
    lo_, hi_ = 0.5, 2.0
    k = brentq(over, lo_, hi_) if over(lo_) * over(hi_) < 0 else (lo_ if abs(over(lo_)) < abs(over(hi_)) else hi_)
    m = score_matrix(lh * k, la * k)
    i, j = np.indices(m.shape)
    tot, diff = i + j, i - j
    out = {kk: v for kk, v in base.items() if kk.startswith(("fair", "double", "draw no bet"))}
    out.update({"over 0.5": m[tot > 0.5].sum(), "over 1.5": m[tot > 1.5].sum(), "over 2.5": m[tot > 2.5].sum(),
                "over 3.5": m[tot > 3.5].sum(), "under 1.5": m[tot < 1.5].sum(), "under 2.5": m[tot < 2.5].sum(),
                "under 3.5": m[tot < 3.5].sum(),
                "btts yes": _recal("btts yes", base["btts yes"]), "btts no": 1 - _recal("btts yes", base["btts yes"]),
                "home clean sheet": m[j == 0].sum(), "away clean sheet": m[i == 0].sum(),
                "home to score": m[i > 0].sum(), "away to score": m[j > 0].sum(),
                "home -1 (win by 2+)": m[diff >= 2].sum(), "away -1 (win by 2+)": m[diff <= -2].sum()})
    out["_goals"] = float((tot * m).sum())
    out["_scale"] = float(k)
    top = np.dstack(np.unravel_index(np.argsort(-m.ravel())[:3], m.shape))[0]
    out["_scores"] = [(int(a), int(b), float(m[a, b])) for a, b in top]
    return out


# ------------------------------------------------------------------ history check

def load_history(directory: Path = DATA_DIR) -> pd.DataFrame:
    frames = []
    for p in glob.glob(str(directory / "*_*.csv")):
        name = os.path.basename(p)[:-4]
        if name.startswith("new_"):
            continue
        df = pd.read_csv(p, encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip", low_memory=False)
        need = {"FTHG", "FTAG", "AvgH", "AvgD", "AvgA", "Avg>2.5", "Avg<2.5", "Date"}
        if need <= set(df.columns):
            frames.append(df[["Date", "FTHG", "FTAG", "AvgH", "AvgD", "AvgA", "Avg>2.5", "Avg<2.5"]].assign(league=name.split("_")[0]))
    d = pd.concat(frames, ignore_index=True)
    num = ["FTHG", "FTAG", "AvgH", "AvgD", "AvgA", "Avg>2.5", "Avg<2.5"]
    d[num] = d[num].apply(pd.to_numeric, errors="coerce")
    d = d.dropna(subset=num)
    d = d[(d[["AvgH", "AvgD", "AvgA", "Avg>2.5", "Avg<2.5"]] > 1.01).all(axis=1)].copy()
    d["date"] = pd.to_datetime(d["Date"], dayfirst=True, errors="coerce")
    return d.reset_index(drop=True)


def _ll(p, y):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def check(d: pd.DataFrame = None) -> pd.DataFrame:
    import statsmodels.api as sm
    d = load_history() if d is None else d
    p = devig(d[["AvgH", "AvgD", "AvgA"]].values)
    r = implied(p)
    y_over = ((d.FTHG + d.FTAG) > 2.5).astype(int).values
    y_btts = ((d.FTHG > 0) & (d.FTAG > 0)).astype(int).values
    mkt_over = (1 / d["Avg>2.5"]) / (1 / d["Avg>2.5"] + 1 / d["Avg<2.5"])
    train = (d["date"] < "2023-07-01").values
    rows = []
    for name, pred, y in (("over 2.5", r.o25.values, y_over), ("btts yes", r.btts.values, y_btts)):
        X = sm.add_constant(np.log(pred / (1 - pred)))
        fit = sm.Logit(y[train], X[train]).fit(disp=0)
        rec = fit.predict(X)
        rows.append({"market": name, "n": len(d), "actual rate": y.mean(), "model mean": pred.mean(),
                     "logloss raw": _ll(pred[~train], y[~train]), "logloss recalibrated": _ll(rec[~train], y[~train]),
                     "logloss bookmaker O/U": _ll(mkt_over.values[~train], y[~train]) if name == "over 2.5" else np.nan,
                     "recal intercept": fit.params[0], "recal slope": fit.params[1]})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(check().round(4).to_string(index=False))
