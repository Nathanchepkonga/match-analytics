"""Does late news (lineups, injuries, team news) show up in the price, and is the price right afterwards?

Lineups and injury news land in the last hours before kickoff, so the move from the pre-match price
(football-data 'Avg' columns, taken early in the week) to the closing price ('AvgC', at kickoff) is where
it is priced. We have no historical lineup feed, so the move is the measurable stand-in for the news.

Questions, all on margin-removed probabilities:
  1. How much better is the closing price than the opening one (log-loss)?  = how much late information there is.
  2. When the market moved toward a side by at least X points, did that side win as often as the CLOSING
     price says? Above it = the market under-reacted to the news; below = it over-reacted. Equal = efficient.
  3. For jackpot-like (balanced) games only.

Run: python -m src.news_move
"""
import glob
import os
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent.parent / "data" / "football_data"
BINS = [0.0, 0.01, 0.02, 0.03, 0.05, 1.0]


def _devig(h, d, a):
    inv = np.column_stack([1 / h, 1 / d, 1 / a])
    return inv / inv.sum(axis=1, keepdims=True)


def load_open_close(directory: Path = DATA_DIR) -> pd.DataFrame:
    frames = []
    for p in glob.glob(str(directory / "*_*.csv")):
        name = os.path.basename(p)[:-4]
        if name.startswith("new_"):
            continue
        df = pd.read_csv(p, encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip", low_memory=False)
        need = {"AvgH", "AvgD", "AvgA", "AvgCH", "AvgCD", "AvgCA", "FTR", "Date"}
        if not need <= set(df.columns):
            continue
        frames.append(pd.DataFrame({"league": name.split("_")[0], "season": name.split("_")[1], "date": df["Date"],
                                    "home": df.get("HomeTeam"), "away": df.get("AwayTeam"), "res": df["FTR"],
                                    **{c: df[c] for c in ["AvgH", "AvgD", "AvgA", "AvgCH", "AvgCD", "AvgCA"]}}))
    d = pd.concat(frames, ignore_index=True)
    num = ["AvgH", "AvgD", "AvgA", "AvgCH", "AvgCD", "AvgCA"]
    d[num] = d[num].apply(pd.to_numeric, errors="coerce")
    d = d[d["res"].isin(["H", "D", "A"])].dropna(subset=num)
    d = d[(d[num] > 1.01).all(axis=1)].copy()
    d["date"] = pd.to_datetime(d["date"], dayfirst=True, errors="coerce")
    po = _devig(d["AvgH"].values, d["AvgD"].values, d["AvgA"].values)
    pc = _devig(d["AvgCH"].values, d["AvgCD"].values, d["AvgCA"].values)
    d[["oH", "oD", "oA"]], d[["cH", "cD", "cA"]] = po, pc
    d["fav_c"] = d[["cH", "cA"]].max(axis=1)
    return d.reset_index(drop=True)


def log_loss(p: np.ndarray, res: pd.Series) -> float:
    idx = res.map({"H": 0, "D": 1, "A": 2}).values
    return float(-np.mean(np.log(np.clip(p[np.arange(len(p)), idx], 1e-9, 1))))


def information_in_the_move(d: pd.DataFrame) -> dict:
    po, pc = d[["oH", "oD", "oA"]].values, d[["cH", "cD", "cA"]].values
    lo, lc = log_loss(po, d["res"]), log_loss(pc, d["res"])
    return {"n": len(d), "logloss_open": lo, "logloss_close": lc, "close_gain_x1e4": (lo - lc) * 1e4}


def reaction_test(d: pd.DataFrame, side: str) -> pd.DataFrame:
    """Matches where the market moved toward `side` (H or A) by a bin of points. Compares the side's actual
    win rate with the opening and closing prices. gap = actual - closing; z uses the closing price."""
    mv = d["c" + side] - d["o" + side]
    rows = []
    for lo, hi in zip(BINS[:-1], BINS[1:]):
        m = (mv >= lo) & (mv < hi) if lo > 0 else (mv > 0) & (mv < hi)
        s = d[m]
        if len(s) < 100:
            continue
        won = (s["res"] == side).mean()
        pc, po = s["c" + side].mean(), s["o" + side].mean()
        se = np.sqrt((s["c" + side] * (1 - s["c" + side])).sum()) / len(s)
        rows.append({"side": side, "moved_toward_by": f"{lo:.0%}-{hi:.0%}" if hi < 1 else f">={lo:.0%}", "n": len(s),
                     "open_p": po, "close_p": pc, "actual": won, "gap_vs_close": won - pc, "z": (won - pc) / se})
    return pd.DataFrame(rows)


def run(balanced_only: bool = True) -> None:
    d = load_open_close()
    print("ALL games:", information_in_the_move(d))
    b = d[d["fav_c"] <= 0.47] if balanced_only else d
    print("Balanced (favourite <= 47%):", information_in_the_move(b))
    out = pd.concat([reaction_test(b, "H"), reaction_test(b, "A")])
    pd.set_option("display.width", 160)
    print(out.round(3).to_string(index=False))


if __name__ == "__main__":
    run()
