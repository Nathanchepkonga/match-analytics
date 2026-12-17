"""Build a SportPesa jackpot card's slips from a ledger slate in one step.

Recipe (documentation/pool_backtest.md, mega_categories.md, prediction_factor_matrix.md R22-R24):
1. Consensus: average the margin-removed prices of every book in `games[].<odds_key>` (no SportPesa,
   no Betika), add any dated news adjustments, then apply the R23 SportPesa tilt.
2. Category: for a 17-game Mega card play 15/15, leaving out the two games with the smallest
   favourite chance (`--category 17` keeps all).
3. S1 = the favourite on every game. `--draws k` puts draws on the k cheapest-draw games instead
   (favourite chance minus draw chance); the default is 0 since the forced-draw rule R24 was dropped
   on 17 Dec 2026 (documentation/flip_test.md: forced draws cost about 0.14 correct each).
4. Partners: slips chosen with S1 fixed to maximise P(at least one slip >= target), each at most
   `--max-changes` games different from S1. No draw quota: a draw appears only where the search picks it.

Run: python -m src.card_builder data/jackpot_ledger/2026-11-29.json --odds-key book_odds_2026-11-27
     [--adjust adj.json] [--category 15] [--slips 3] [--save]
"""
import argparse
import itertools
import json
from typing import Dict, List

import numpy as np

from src.crowd_model import crowd_shares
from src.slip_optimizer import chance, draw_cost_order, sportpesa_tilt

L = "HDA"
ALPHA, DELTA = 1.724, -0.177


def devig(odds) -> np.ndarray:
    inv = 1 / np.asarray(odds, dtype=float)
    return inv / inv.sum()


def consensus(games: List[Dict], key: str, adjust: Dict = None) -> np.ndarray:
    """Mean margin-removed chances across books, plus news adjustments (points), then the R23 tilt."""
    adjust = adjust or {}
    rows = []
    for g in games:
        books = g.get(key) or {}
        if not books:
            raise ValueError(f"game {g['n']} has no prices under {key}")
        p = np.mean([devig(v) for v in books.values()], axis=0)
        a = adjust.get(str(g["n"]))
        if a:
            p = p + np.asarray(a["points"]) / 100
        rows.append(p)
    return sportpesa_tilt(np.array(rows))


def partners(p: np.ndarray, s1: np.ndarray, n: int = 2, target: int = 10, max_changes: int = 3,
             min_draws: int = 0, max_draws: int = None, n_vary: int = 8) -> List[np.ndarray]:
    """Exact search over the closest / cheapest-draw games for `n` slips that, with S1, maximise
    P(at least one slip >= target)."""
    k = len(p)
    gap = np.sort(p, 1)[:, 2] - np.sort(p, 1)[:, 1]
    dcost = p.max(1) - p[:, 1]
    vary = sorted(set(np.argsort(gap)[: n_vary - 2]) | set(np.argsort(dcost)[:4]))[:n_vary]
    rest = np.setdiff1d(np.arange(k), vary)
    pats = np.array(list(itertools.product(range(3), repeat=len(vary))), dtype=np.int8)
    p_out = np.prod(p[vary][np.arange(len(vary)), pats], axis=1)
    match = (pats[:, None, :] == pats[None, :, :]).sum(2)
    dist = np.array([1.0])
    for i in rest:
        q = p[i, s1[i]]
        dist = np.convolve(dist, [1 - q, q])
    tail = np.concatenate([dist[::-1].cumsum()[::-1], [0.0]])

    def score(best):
        return float(tail[np.clip(target - best, 0, len(tail) - 1)] @ p_out)

    s1v = s1[vary]
    s1i = int(np.where((pats == s1v).all(1))[0][0])
    nd = (pats == 1).sum(1) + int((s1[rest] == 1).sum())
    diff = (pats != s1v).sum(1)
    hi = k if max_draws is None else max_draws
    ok = np.where((nd >= min_draws) & (nd <= hi) & (diff >= 1) & (diff <= max_changes))[0]
    chosen, best = [], match[:, s1i].copy()
    for _ in range(n):
        c = int(ok[int(np.argmax([score(np.maximum(best, match[:, x])) for x in ok]))])
        chosen.append(c)
        best = np.maximum(best, match[:, c])
    for j in range(n):  # one refinement pass
        other = match[:, s1i].copy()
        for i, c in enumerate(chosen):
            if i != j:
                other = np.maximum(other, match[:, c])
        chosen[j] = int(ok[int(np.argmax([score(np.maximum(other, match[:, x])) for x in ok]))])
    out = []
    for c in chosen:
        s = s1.copy()
        s[vary] = pats[c]
        out.append(s)
    return out


def build(slate: Dict, key: str, adjust: Dict = None, category: int = 15, n_slips: int = 3,
          n_draws: int = 0, target: int = 10, max_changes: int = 3) -> Dict:
    games = slate["games"]
    probs = consensus(games, key, adjust)
    keep = np.arange(len(games))
    if len(games) == 17 and category < 17:
        keep = np.sort(np.argsort(-probs.max(1))[:category])
    p = probs[keep]
    fav = p.argmax(1)
    s1 = fav.copy()
    s1[draw_cost_order(p)[:n_draws]] = 1
    slips = [s1] + (partners(p, s1, n_slips - 1, target, max_changes) if n_slips > 1 else [])
    q = crowd_shares(p, ALPHA, DELTA)
    value = lambda s: float(np.prod(p[np.arange(len(p)), s]) / np.prod(q[np.arange(len(p)), s]))
    sims = dict(sims=300_000) if len(p) > 13 else {}

    def stats(s):
        return {"expected": round(float(p[np.arange(len(p)), s].sum()), 2),
                **{f"P>={t}": round(100 * chance(p, [s], t, **sims), 3) for t in (target, target + 1, target + 2)},
                "all_correct": f"1 in {1 / np.prod(p[np.arange(len(p)), s]):,.0f}"}

    def picks(s):
        out = ["-"] * len(games)
        for j, gi in enumerate(keep):
            out[gi] = L[s[j]]
        return " ".join(out)

    return {
        "probs": probs, "keep": keep, "slips": slips, "picks": [picks(s) for s in slips],
        "per_slip": {**{f"S{i + 1}": stats(s) for i, s in enumerate(slips)}, "favourites": stats(fav)},
        "set": {f"P_any>={t}": round(100 * chance(p, slips, t, **sims), 3) for t in (target, target + 1, target + 2)},
        "value_ratio_S1_vs_fav": round(value(s1) / value(fav), 2),
        "draw_games": [int(keep[i]) + 1 for i in draw_cost_order(p)[:n_draws]],
        "left_out": [int(i) + 1 for i in np.setdiff1d(np.arange(len(games)), keep)],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slate")
    ap.add_argument("--odds-key", required=True)
    ap.add_argument("--adjust")
    ap.add_argument("--category", type=int, default=15)
    ap.add_argument("--slips", type=int, default=3)
    ap.add_argument("--draws", type=int, default=0, help="draws in S1 on the cheapest-draw games (R24 dropped: 0)")
    ap.add_argument("--save", action="store_true")
    a = ap.parse_args()
    slate = json.load(open(a.slate, encoding="utf-8"))
    adjust = json.load(open(a.adjust, encoding="utf-8")) if a.adjust else {}
    r = build(slate, a.odds_key, adjust, a.category, a.slips, n_draws=a.draws)
    for i, g in enumerate(slate["games"]):
        pr = r["probs"][i]
        s = np.sort(pr)
        print(f"{g['n']:>2} {g['home'][:16]:<16} v {g['away'][:16]:<16} {100*pr[0]:5.1f} {100*pr[1]:5.1f} {100*pr[2]:5.1f}"
              f"  fav {L[pr.argmax()]} gap {100*(s[2]-s[1]):4.1f} dcost {100*(pr.max()-pr[1]):4.1f}")
    print("left out:", r["left_out"], " S1 draws on:", r["draw_games"])
    for i, pk in enumerate(r["picks"]):
        print(f"S{i + 1}", pk)
    print(json.dumps(r["per_slip"]), "\nset:", r["set"], " value ratio S1/fav:", r["value_ratio_S1_vs_fav"])
    if a.save:
        for i, g in enumerate(slate["games"]):
            g[f"probs_{a.odds_key}"] = [round(float(x), 4) for x in r["probs"][i]]
            if str(g["n"]) in adjust:
                g["adjustment"] = adjust[str(g["n"])]
        slate[f"build_{a.odds_key}"] = {"picks": r["picks"], "per_slip": r["per_slip"], "set": r["set"],
                                        "value_ratio_S1_vs_fav": r["value_ratio_S1_vs_fav"],
                                        "left_out": r["left_out"], "draw_games": r["draw_games"]}
        json.dump(slate, open(a.slate, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
