"""Do season-to-date shot numbers add anything to the closing price?

Same design as match_context.test_signals: a binomial GLM with the closing price as offset, trained on
matches before July 2023 and scored on later ones (held-out log-loss gain), |z| > 3 to count.

Signals, each team's season so far (before the match, at least 6 games played):
- sot_diff: home team's share of shots on target in its games minus the away team's.
- pdo_diff: (goals per shot on target + share of opponents' shots on target kept out), home minus away -
  high means results running ahead of shots ("hot").
- ppg_minus_sot: points-per-game difference not explained by the shot-share difference.

Run 8 Dec 2026 on 49,641 matches (2019-20 to 2025-26): sot_diff helps a little on all games
(home win z 5.1, gain 3.4e-4) but nothing in balanced games (favourite <= 47%: z 0.5, gain < 0);
pdo_diff adds nothing anywhere.
"""
import glob
import os
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

DATA_DIR = Path(__file__).parent.parent / "data" / "football_data"
NEED = ["HomeTeam", "AwayTeam", "FTHG", "FTAG", "HST", "AST", "AvgCH", "AvgCD", "AvgCA", "Date"]


def load(directory: Path = DATA_DIR) -> pd.DataFrame:
    frames = []
    for p in glob.glob(str(directory / "*_*.csv")):
        name = os.path.basename(p)[:-4]
        if name.startswith("new_"):
            continue
        d = pd.read_csv(p, encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip", low_memory=False)
        if set(NEED) <= set(d.columns):
            frames.append(d[NEED].assign(league=name.split("_")[0], season=name.split("_")[1]))
    d = pd.concat(frames, ignore_index=True)
    num = ["FTHG", "FTAG", "HST", "AST", "AvgCH", "AvgCD", "AvgCA"]
    d[num] = d[num].apply(pd.to_numeric, errors="coerce")
    d = d.dropna(subset=num)
    d = d[(d[["AvgCH", "AvgCD", "AvgCA"]] > 1.01).all(axis=1)]
    d["date"] = pd.to_datetime(d["Date"], dayfirst=True, errors="coerce")
    d = d.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
    inv = 1 / d[["AvgCH", "AvgCD", "AvgCA"]].values
    d["pH"], d["pD"], d["pA"] = (inv / inv.sum(1, keepdims=True)).T
    return d


def add_signals(d: pd.DataFrame, min_games: int = 6) -> pd.DataFrame:
    d = d.copy()
    d["mid"] = d.index
    key = d["league"] + d["season"]
    L = pd.concat([
        pd.DataFrame(dict(mid=d.mid, key=key, team=d.HomeTeam, gf=d.FTHG, ga=d.FTAG, st=d.HST, sta=d.AST, side="H")),
        pd.DataFrame(dict(mid=d.mid, key=key, team=d.AwayTeam, gf=d.FTAG, ga=d.FTHG, st=d.AST, sta=d.HST, side="A"))])
    L = L.sort_values("mid")
    L["pts"] = np.select([L.gf > L.ga, L.gf == L.ga], [3, 1], 0)
    g = L.groupby(["key", "team"])
    for c in ["gf", "ga", "st", "sta", "pts"]:
        L["c_" + c] = g[c].cumsum() - L[c]            # before this match only
    L["n"] = g.cumcount()
    L["sot_share"] = L.c_st / (L.c_st + L.c_sta)
    L["pdo"] = L.c_gf / L.c_st.clip(lower=1) + 1 - L.c_ga / L.c_sta.clip(lower=1)
    L["ppg"] = L.c_pts / L.n.clip(lower=1)
    L.loc[L.n < min_games, ["sot_share", "pdo", "ppg"]] = np.nan
    H, A = L[L.side == "H"].set_index("mid"), L[L.side == "A"].set_index("mid")
    d["sot_diff"] = H.sot_share - A.sot_share
    d["pdo_diff"] = H.pdo - A.pdo
    d["ppg_minus_sot"] = (H.ppg - A.ppg) - 6 * (H.sot_share - A.sot_share)
    d["abs_sot"] = d["sot_diff"].abs()
    d["hw"] = (d.FTHG > d.FTAG).astype(int)
    d["aw"] = (d.FTAG > d.FTHG).astype(int)
    d["dr"] = (d.FTHG == d.FTAG).astype(int)
    d["train"] = d["date"] < "2023-07-01"
    return d


def _logit(p):
    p = p.clip(0.01, 0.99)
    return np.log(p / (1 - p))


def _test(s: pd.DataFrame, target: str, price: str, f: str) -> dict:
    t = s.dropna(subset=[f])
    tr, te = t[t.train], t[~t.train]
    mu, sd = tr[f].mean(), tr[f].std()
    X = lambda x: sm.add_constant(((x[f] - mu) / sd).values, has_constant="add")
    fit = lambda x, Z: sm.GLM(x[target], Z, family=sm.families.Binomial(), offset=_logit(x[price])).fit()

    def ll(m, Z, x):
        p = m.predict(Z, offset=_logit(x[price])).clip(1e-6, 1 - 1e-6)
        return -np.mean(x[target] * np.log(p) + (1 - x[target]) * np.log(1 - p))
    m0, m1 = fit(tr, np.ones((len(tr), 1))), fit(tr, X(tr))
    gain = ll(m0, np.ones((len(te), 1)), te) - ll(m1, X(te), te)
    full = fit(t, sm.add_constant(((t[f] - t[f].mean()) / t[f].std()).values))
    return dict(n=len(t), outcome=target, signal=f, coef_per_sd=full.params.iloc[1], z=full.tvalues.iloc[1],
                heldout_gain_x1e4=gain * 1e4)


def run(d: pd.DataFrame = None) -> pd.DataFrame:
    d = add_signals(load() if d is None else d)
    fav = d[["pH", "pA"]].max(axis=1)
    rows = []
    for name, s in [("all", d), ("balanced", d[fav <= 0.47])]:
        for f in ["sot_diff", "pdo_diff", "ppg_minus_sot"]:
            rows += [{"games": name, **_test(s, "hw", "pH", f)}, {"games": name, **_test(s, "aw", "pA", f)}]
        rows.append({"games": name, **_test(s, "dr", "pD", "abs_sot")})
    out = pd.DataFrame(rows)
    out["significant"] = out["z"].abs() > 3.0
    return out


if __name__ == "__main__":
    print(run().round(3).to_string(index=False))
