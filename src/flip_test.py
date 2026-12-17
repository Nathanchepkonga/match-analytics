"""Can a losing slip be "flipped" into a winning one?

The idea tested (user, 17 Dec 2026): our slips get about 4 of 17 right, so the other 13 picks are wrong;
flip them and get about 12 right. A football game has three outcomes, so a wrong pick leaves two others.
This module measures what each flip actually scores on SportPesa's own Mega cards (archive matched to
closing odds) and on the user's recorded slips.

Run: python -m src.flip_test
"""
import glob
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).parent.parent
GAMES = ROOT / "data" / "sportpesa_archive" / "mega_games.csv"
LEDGER = ROOT / "data" / "jackpot_ledger"
HDA = "HDA"


def archive_games() -> pd.DataFrame:
    """Played archive games that have closing odds, with margin-removed chances and the result."""
    g = pd.read_csv(GAMES)
    cols = {"H": None, "D": None, "A": None}
    for k in cols:
        for cand in (f"p{k}", f"p_{k.lower()}", f"close_{k}", f"AvgC{k}"):
            if cand in g:
                cols[k] = cand
                break
    g = g[g["result"].isin(list(HDA))].dropna(subset=list(cols.values())).copy()
    p = g[list(cols.values())].to_numpy(float)
    if p.max() > 1.0:                      # decimal odds -> chances
        p = 1 / p
    p = p / p.sum(1, keepdims=True)
    g["pH"], g["pD"], g["pA"] = p.T
    g["y"] = g["result"].map(HDA.index)
    return g


def rank_slips(p: np.ndarray) -> dict:
    """Picks by price rank: 1st choice (favourite), 2nd choice, 3rd choice, and all draws."""
    order = np.argsort(-p, axis=1)
    return {"favourite (1st choice)": order[:, 0], "2nd choice": order[:, 1], "3rd choice": order[:, 2],
            "draw everywhere": np.ones(len(p), dtype=int)}


def card_scores(g: pd.DataFrame, full_only: bool = True) -> pd.DataFrame:
    """Score each method per card. full_only keeps cards whose 17 played games all have odds."""
    rows = []
    for card, c in g.groupby("card"):
        if full_only and len(c) < 17:
            continue
        p = c[["pH", "pD", "pA"]].to_numpy(); y = c["y"].to_numpy()
        fav = p.argmax(1)
        row = {"card": card, "games": len(c)}
        for name, s in rank_slips(p).items():
            row[name] = int((s == y).sum())
        # the flip: on every game, pick one of the two outcomes the favourites slip did NOT pick, at random
        rng = np.random.default_rng(int(card))
        other = np.array([rng.choice([k for k in range(3) if k != f]) for f in fav])
        row["flip at random"] = int((other == y).sum())
        # the best possible flip: told exactly which favourite picks lose, switch only those to the 2nd choice
        wrong = fav != y
        oracle = fav.copy(); oracle[wrong] = np.argsort(-p, axis=1)[wrong, 1]
        row["oracle flip (knows which picks lose)"] = int((oracle == y).sum())
        rows.append(row)
    return pd.DataFrame(rows)


def ledger_misses() -> pd.DataFrame:
    """Every pick on the user's recorded slips with a result: was it right, and if not, what happened."""
    rows = []
    for f in sorted(glob.glob(str(LEDGER / "*.json"))):
        d = json.load(open(f))
        G = d["games"]
        res = [g.get("result") for g in G]
        if not all(r in HDA for r in res if r) or not all(res):
            continue
        for s in d.get("slips", []):
            pk = [{"1": "H", "X": "D", "2": "A"}.get(x, x) for x in s["picks"].split()]
            if len(pk) != len(G):
                continue
            for i, x in enumerate(pk):
                if x in HDA:
                    rows.append({"slate": Path(f).stem, "slip": s["name"], "pick": x, "result": res[i], "ok": x == res[i]})
    return pd.DataFrame(rows)


def run() -> None:
    g = archive_games()
    sc = card_scores(g)
    print(f"SportPesa Mega cards fully priced: {len(sc)} ({len(g)} priced games in all)")
    print(sc.drop(columns=["card", "games"]).agg(["mean", "min", "max"]).T.round(2).to_string())
    print("\nAll priced archive games, hit rate by method:")
    p = g[["pH", "pD", "pA"]].to_numpy(); y = g["y"].to_numpy()
    for name, s in rank_slips(p).items():
        print(f"  {name:<24} {100 * (s == y).mean():5.1f}%  -> {17 * (s == y).mean():.1f} of 17")
    L = ledger_misses()
    if len(L):
        per = L.groupby(["slate", "slip"]).ok.agg(["sum", "size"])
        print(f"\nUser's recorded slips: {len(per)} slips, mean {per['sum'].mean():.2f} correct of {per['size'].mean():.1f} played")
        w = L[~L.ok]
        print(f"Wrong picks: {len(w)}. A 'flip' must choose between the two other outcomes; the result was the draw in "
              f"{100 * (w.result == 'D').mean():.0f}% of misses, a home win in {100 * (w.result == 'H').mean():.0f}%, "
              f"an away win in {100 * (w.result == 'A').mean():.0f}%.")


if __name__ == "__main__":
    run()
