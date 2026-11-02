"""Psychology and state of a match: what is it worth to each side, and how tired are they?

Everything is computed from results BEFORE kickoff (no peeking) for any match history frame with
columns league, season, date, home, away, hg, ag:

  stakes     how much the table still matters to a team (title / drop pressure, scaled by games left)
  dead_rubber late season and nothing left to win or lose
  rest       days since the team's previous league game, and games in the last 14 / 30 days
  mood       points per game over the last 5 vs its season so far; current losing streak
  derby      optional, from a caller-supplied set of pairs (no reliable public source for it)

Limits (stated, not hidden): only league games are counted, so cup and European fatigue is
invisible; stakes are table-maths, not interviews or team news.

`test_signals` checks each signal the way src/draw_factors.py does: does it add anything the
closing price does not already say? Fitted on matches before 2023-07, scored after.

Run: python -m src.match_context
"""
import difflib
from pathlib import Path
from typing import Iterable, Optional

import numpy as np
import pandas as pd
import statsmodels.api as sm

SAFE_FROM_BOTTOM = 4          # the 4th-lowest team is the first one outside a 3-team drop zone
MIN_GAMES = 6


def _long(d: pd.DataFrame) -> pd.DataFrame:
    """One row per team per match, with points scored."""
    h = pd.DataFrame({"i": d.index, "league": d["league"], "season": d["season"], "date": d["date"],
                      "team": d["home"], "gf": d["hg"], "ga": d["ag"], "side": "h"})
    a = pd.DataFrame({"i": d.index, "league": d["league"], "season": d["season"], "date": d["date"],
                      "team": d["away"], "gf": d["ag"], "ga": d["hg"], "side": "a"})
    long = pd.concat([h, a], ignore_index=True)
    long["pts"] = np.where(long["gf"] > long["ga"], 3, np.where(long["gf"] == long["ga"], 1, 0))
    return long.sort_values(["league", "season", "team", "date", "i"], kind="stable").reset_index(drop=True)


def _rest_and_load(long: pd.DataFrame) -> pd.DataFrame:
    """Days since the previous league game and games played in the previous 14 / 30 days."""
    g = long.groupby(["league", "season", "team"], sort=False)["date"]
    long["rest"] = (long["date"] - g.shift()).dt.days
    for days in (14, 30):
        counts = np.zeros(len(long), dtype=int)
        for _, idx in long.groupby(["league", "season", "team"], sort=False).indices.items():
            dates = long["date"].values[idx].astype("datetime64[D]")
            lo = np.searchsorted(dates, dates - np.timedelta64(days, "D"), side="left")
            counts[idx] = np.arange(len(idx)) - lo
        long[f"g{days}"] = counts
    return long


def _form(long: pd.DataFrame) -> pd.DataFrame:
    """Last-5 points per game, season points per game so far, losing streak (all pre-match)."""
    grp = long.groupby(["league", "season", "team"], sort=False)
    long["gp"] = grp.cumcount()
    long["pts_pre"] = grp["pts"].transform(lambda s: s.cumsum().shift(fill_value=0))
    long["ppg_pre"] = long["pts_pre"] / long["gp"].replace(0, np.nan)
    long["last5"] = grp["pts"].transform(lambda s: s.shift().rolling(5, min_periods=3).mean())
    lost = (long["pts"] == 0).astype(int)
    long["_lost"] = lost
    streak = np.zeros(len(long), dtype=int)
    for _, idx in grp.indices.items():
        run, vals = 0, lost.values[idx]
        for k, v in enumerate(vals):
            streak[idx[k]] = run          # streak going INTO this match
            run = run + 1 if v else 0
    long["loss_streak"] = streak
    return long


def _stakes(long: pd.DataFrame) -> pd.DataFrame:
    """How alive is the title / the drop for each team going into each match?"""
    top, bottom, rem = (np.full(len(long), np.nan) for _ in range(3))
    for _, idx in long.groupby(["league", "season"], sort=False).indices.items():
        sub = long.iloc[idx]
        n = sub["team"].nunique()
        season_len = 2 * (n - 1)
        days = np.sort(sub["date"].unique())
        pts = sub.pivot_table(index="date", columns="team", values="pts", aggfunc="sum").reindex(days).fillna(0)
        cum = pts.cumsum().shift(fill_value=0)                      # points BEFORE each date
        arr = np.sort(cum.values, axis=1)
        leader = arr[:, -1]
        safe = arr[:, max(n - SAFE_FROM_BOTTOM, 0)]
        di = np.searchsorted(days, sub["date"].values)
        ti = cum.columns.get_indexer(sub["team"])
        mine = cum.values[di, ti]
        left = np.maximum(season_len - sub["gp"].values, 1)
        room = 3 * left + 3
        top[idx] = np.clip(1 - (leader[di] - mine) / room, 0, 1)
        bottom[idx] = np.clip(1 - (mine - safe[di]) / room, 0, 1)
        rem[idx] = left / season_len
    long["top_pressure"], long["bottom_pressure"], long["season_left"] = top, bottom, rem
    long["stakes"] = np.maximum(long["top_pressure"], long["bottom_pressure"])
    long["dead"] = ((long["stakes"] < 0.1) & (long["season_left"] < 0.3)).astype(int)
    return long


def add_context(d: pd.DataFrame, derbies: Optional[Iterable[frozenset]] = None) -> pd.DataFrame:
    """Return d with h_*/a_* context columns and match-level signals."""
    d = d.sort_values("date", kind="stable").reset_index(drop=True)
    long = _stakes(_form(_rest_and_load(_long(d))))
    keep = ["rest", "g14", "g30", "gp", "last5", "ppg_pre", "loss_streak", "stakes", "top_pressure",
            "bottom_pressure", "dead", "season_left"]
    out = d.copy()
    for side, pre in (("h", "h_"), ("a", "a_")):
        part = long[long["side"] == side].set_index("i")[keep]
        for c in keep:
            out[pre + c] = part[c]
    out["rest_diff"] = (out["h_rest"].clip(upper=14) - out["a_rest"].clip(upper=14))
    out["min_rest"] = out[["h_rest", "a_rest"]].min(axis=1).clip(upper=14)
    out["cong_diff"] = out["h_g14"] - out["a_g14"]
    out["stakes_diff"] = out["h_stakes"] - out["a_stakes"]
    out["stakes_sum"] = out["h_stakes"] + out["a_stakes"]
    out["any_dead"] = out[["h_dead", "a_dead"]].max(axis=1)
    out["mood_diff"] = (out["h_last5"] - out["h_ppg_pre"]) - (out["a_last5"] - out["a_ppg_pre"])
    out["max_loss_streak"] = out[["h_loss_streak", "a_loss_streak"]].max(axis=1)
    if derbies:
        pairs = set(derbies)
        out["derby"] = [int(frozenset((h, a)) in pairs) for h, a in zip(out["home"], out["away"])]
    return out[(out["h_gp"] >= MIN_GAMES) & (out["a_gp"] >= MIN_GAMES)]


# ---------------------------------------------------------------- does a signal add to the price?

SYMMETRIC = ["min_rest", "stakes_sum", "any_dead", "max_loss_streak"]            # tested for draws
FAV_ORIENTED = ["rest_adv", "stakes_adv", "mood_adv", "cong_adv"]                 # tested for fav win


def _logit(p):
    return np.log(p / (1 - p))


def prepare(d: pd.DataFrame) -> pd.DataFrame:
    """Add favourite-oriented signals and the outcomes to test. Needs pH, pD, pA and hg, ag."""
    d = d.copy()
    fav_home = d["pH"] >= d["pA"]
    sign = np.where(fav_home, 1, -1)
    d["fav_p"] = d[["pH", "pA"]].max(axis=1)
    d["rest_adv"] = sign * d["rest_diff"]
    d["stakes_adv"] = sign * d["stakes_diff"]
    d["mood_adv"] = sign * d["mood_diff"]
    d["cong_adv"] = -sign * d["cong_diff"]          # fewer recent games is the advantage
    d["draw"] = (d["hg"] == d["ag"]).astype(int)
    d["fav_win"] = np.where(fav_home, d["hg"] > d["ag"], d["ag"] > d["hg"]).astype(int)
    d["train"] = d["date"] < "2023-07-01"
    return d


def test_signals(d: pd.DataFrame, balanced_only: bool = True) -> pd.DataFrame:
    """Each signal on top of the closing price. gain = held-out log-loss improvement (>0 helps)."""
    s = d[d["fav_p"] <= 0.47] if balanced_only else d
    plan = [("draw", "pD", c) for c in SYMMETRIC] + [("fav_win", "fav_p", c) for c in FAV_ORIENTED]
    rows = []
    for target, price, f in plan:
        t = s.dropna(subset=[f, price, target])
        tr, te = t[t["train"]], t[~t["train"]]
        if len(tr) < 1000 or len(te) < 500:
            continue
        mu, sd = tr[f].mean(), tr[f].std() or 1.0
        z = lambda df: (df[f] - mu) / sd
        off = lambda df: _logit(df[price].clip(0.01, 0.99))
        fit = lambda df, X: sm.GLM(df[target], X, family=sm.families.Binomial(), offset=off(df)).fit()
        m0 = fit(tr, np.ones((len(tr), 1)))
        m1 = fit(tr, sm.add_constant(z(tr)))

        def ll(m, X, df):
            p = m.predict(X, offset=off(df)).clip(1e-6, 1 - 1e-6)
            return -np.mean(df[target] * np.log(p) + (1 - df[target]) * np.log(1 - p))
        gain = ll(m0, np.ones((len(te), 1)), te) - ll(m1, sm.add_constant(z(te), has_constant="add"), te)
        full = fit(t, sm.add_constant((t[f] - t[f].mean()) / (t[f].std() or 1.0)))
        rows.append({"outcome": target, "signal": f, "n": len(t), "coef_per_sd": full.params.iloc[1],
                     "z": full.tvalues.iloc[1], "heldout_gain_x1e4": gain * 1e4})
    out = pd.DataFrame(rows)
    if len(out):
        out["significant"] = out["z"].abs() > 3.0           # ~Bonferroni for the 8 tests above
    return out


# ---------------------------------------------------------------- live card helper

_ALIASES = {"rennais": "rennes", "rc celta de vigo": "celta", "bern": "", "borussia": "",
            "sampdoria genoa": "sampdoria", "olympique lyon": "lyon", "fc koln": "koeln"}


def _match_team(name: str, candidates: list) -> Optional[str]:
    from src.sportpesa_archive import similarity
    key = name.lower()
    for a, b in _ALIASES.items():
        key = key.replace(a, b)
    scored = [(similarity(key.strip(), c), c) for c in candidates]
    best = max(scored, default=(0, None))
    return best[1] if best[0] >= 0.7 else None


def describe(row: pd.Series) -> str:
    """One plain-English line for a fixture's context row (used on the page and in notes)."""
    bits = []
    for side, label in (("h", row.get("home", "Home")), ("a", row.get("away", "Away"))):
        if row[side + "_dead"]:
            bits.append(f"{label}: nothing left to play for")
        elif row[side + "_season_left"] < 0.5 and row[side + "_bottom_pressure"] > 0.7:
            bits.append(f"{label}: fighting the drop")
        elif row[side + "_season_left"] < 0.5 and row[side + "_top_pressure"] > 0.7:
            bits.append(f"{label}: still in the title/top race")
        if pd.notna(row[side + "_rest"]) and row[side + "_rest"] <= 3:
            bits.append(f"{label}: only {int(row[side + '_rest'])} days rest")
        if row[side + "_loss_streak"] >= 3:
            bits.append(f"{label}: {int(row[side + '_loss_streak'])} defeats running")
    return "; ".join(bits) or "no strong state signal"


LIVE_DIR = Path(__file__).parent.parent / "data" / "football_data_live"
CURRENT_SEASON = "2627"


def download_live(divisions: Iterable[str], directory: Path = LIVE_DIR, season: str = CURRENT_SEASON) -> None:
    """Fetch the current season's CSVs into their own folder (kept apart from the study data)."""
    import urllib.request
    directory.mkdir(parents=True, exist_ok=True)
    for div in divisions:
        req = urllib.request.Request(f"https://www.football-data.co.uk/mmz4281/{season}/{div}.csv",
                                     headers={"User-Agent": "Mozilla/5.0 (research)"})
        (directory / f"{div}_{season}.csv").write_bytes(urllib.request.urlopen(req, timeout=30).read())


def live_context(fixtures: pd.DataFrame, directory: Path = LIVE_DIR) -> pd.DataFrame:
    """Context for upcoming games. fixtures needs home, away, date. Teams are matched to the current
    season's history by name; unmatched teams (leagues football-data does not cover) are returned
    with matched=False and no numbers."""
    from src.draw_factors import load_matches
    hist = load_matches(directory)
    hist["season"] = hist["season"].astype(str)
    hist = hist[hist["date"] < pd.to_datetime(fixtures["date"]).min()]      # only what was known beforehand
    teams = {}
    for _, r in hist.iterrows():
        teams.setdefault(r["home"], (r["league"], r["season"]))
        teams.setdefault(r["away"], (r["league"], r["season"]))
    names = list(teams)
    extra = []
    for k, f in fixtures.reset_index(drop=True).iterrows():
        h, a = _match_team(f["home"], names), _match_team(f["away"], names)
        if h and a and teams[h][0] == teams[a][0]:
            extra.append(dict(league=teams[h][0], season=teams[h][1], date=pd.Timestamp(f["date"]),
                              home=h, away=a, hg=0, ag=0, _k=k))
    if not extra:
        return fixtures.assign(matched=False)
    ex = pd.DataFrame(extra)
    base = hist[["league", "season", "date", "home", "away", "hg", "ag"]].assign(_k=-1)
    ctx = add_context(pd.concat([base, ex], ignore_index=True))
    ctx = ctx[ctx["_k"] >= 0].set_index("_k")
    out = fixtures.reset_index(drop=True).join(ctx.drop(columns=["league", "season", "date", "home", "away", "hg", "ag"]))
    out["matched"] = out.index.isin(ctx.index)
    return out


if __name__ == "__main__":
    from src.draw_factors import load_matches
    m = load_matches()
    m = m.dropna(subset=["season"])
    m["season"] = m["season"].astype(str)
    ctx = prepare(add_context(m))
    pd.set_option("display.width", 160)
    print(f"{len(ctx):,} matches with context")
    print(test_signals(ctx).round(3).to_string(index=False))
