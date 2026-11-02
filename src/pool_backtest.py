"""Search for an edge in the Mega Jackpot Pro pool, using what SportPesa actually paid.

For every archive card, play one KSh 99 slip per strategy and per category (13-17 games, the k
games with the clearest favourite among those we have closing odds for), score it against the real
results and pay it the real per-winner amount for the tier it reached (the whole tier pool if
nobody won that tier). Strategies trade hit chance against crowd popularity:

    pick = argmax_o  log p(o) - lam * log q(o)

where p is the margin-removed closing price and q the crowd's pick share from src/crowd_model.py.
lam = 0 is the favourite; larger lam leans to outcomes the crowd under-plays (draws, unfashionable
sides). "draws3" is favourites with draws on the three cheapest-draw games.

Run: python -m src.pool_backtest
"""
import json

import numpy as np
import pandas as pd

from src.archive_study import load
from src.crowd_model import crowd_shares
from src.sportpesa_archive import ARCHIVE

ALPHA, DELTA = 1.724, -0.177
CAT2TIER = {
    17: {"Jackpot": 17, "Category1": 16, "Category2": 15, "Category3": 14, "Category4": 13, "Category5": 12},
    16: {"Jackpot": 16, "Category1": 15, "Category2": 14, "Category3": 13, "Category4": 12, "Category5": 11},
    15: {"Jackpot": 15, "Category1": 14, "Category2": 13, "Category3": 12, "Category4": 11, "Category5": 10},
    14: {"Jackpot": 14, "Category1": 13, "Category2": 12, "Category3": 11, "Category4": 10},
    13: {"Jackpot": 13, "Category1": 12, "Category2": 11, "Category3": 10},
}
STRATEGIES = ["fav", "lam0.25", "lam0.5", "lam1.0", "draws3"]


def picks_for(p: np.ndarray, strategy: str) -> np.ndarray:
    if strategy == "fav":
        return p.argmax(1)
    if strategy == "draws3":
        out = p.argmax(1)
        cost = p.max(1) - p[:, 1]
        out[np.argsort(cost)[:3]] = 1
        return out
    lam = float(strategy[3:])
    q = crowd_shares(p, ALPHA, DELTA)
    return np.argmax(np.log(p) - lam * np.log(q), axis=1)


def payout(card_w: dict, k: int, hits: int) -> float:
    for cat, prize, n, amt in card_w.get(f"{k}/{k}", []):
        if CAT2TIER[k].get(cat) == hits:
            if n > 0 and amt > 0:
                return float(amt)
            if n == 0 and prize > 0:
                return float(prize)
    return 0.0


def run() -> pd.DataFrame:
    g = load()
    arch = {c["h"]: c for c in json.loads(open(ARCHIVE, encoding="utf-8").read())}
    rows = []
    for card, d in g.groupby("card"):
        d = d[d["has_odds"] & d["played"]].sort_values("n")
        if int(card) not in arch or len(d) < 13:
            continue
        p_all = d[["pH", "pD", "pA"]].values
        res_all = d["result"].map({"H": 0, "D": 1, "A": 2}).values
        order = np.argsort(-p_all.max(1))
        for k in (17, 16, 15, 14, 13):
            if len(d) < k:
                continue
            sel = np.sort(order[:k])
            p, res = p_all[sel], res_all[sel]
            for s in STRATEGIES:
                pk = picks_for(p, s)
                hits = int((pk == res).sum())
                rows.append({"card": int(card), "category": k, "strategy": s, "hits": hits,
                             "won": payout(arch[int(card)]["w"], k, hits),
                             "half": "early" if int(card) <= 100 else "late"})
    return pd.DataFrame(rows)


def summary(t: pd.DataFrame) -> pd.DataFrame:
    out = t.groupby(["category", "strategy"]).agg(cards=("card", "size"), bonus_wins=("won", lambda x: int((x > 0).sum())),
                                                  won=("won", "sum")).reset_index()
    out["staked"] = 99 * out["cards"]
    out["return_per_99"] = (99 * out["won"] / out["staked"]).round(1)
    for h in ("early", "late"):
        s = t[t["half"] == h].groupby(["category", "strategy"])["won"].agg(["sum", "size"])
        out = out.merge((99 * s["sum"] / (99 * s["size"])).round(1).rename(f"ret_{h}").reset_index(), on=["category", "strategy"])
    return out


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    t = run()
    print(summary(t).to_string(index=False))
