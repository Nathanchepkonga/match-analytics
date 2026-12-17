import numpy as np

from src.card_builder import build, consensus, devig


def _slate(n=17, seed=0):
    rng = np.random.default_rng(seed)
    games = []
    for i in range(n):
        p = rng.dirichlet([4, 3, 4])
        p = 0.6 * p + 0.4 * np.array([0.38, 0.28, 0.34])
        games.append({"n": i + 1, "home": f"H{i}", "away": f"A{i}",
                      "book": {"x": list(np.round(1 / (p * 1.05), 2)), "y": list(np.round(1 / (p * 1.06), 2))}})
    return {"games": games}


def test_devig_sums_to_one():
    assert abs(devig([2.5, 3.2, 2.9]).sum() - 1) < 1e-9


def test_consensus_adjustment_moves_probs():
    s = _slate()
    base = consensus(s["games"], "book")
    adj = consensus(s["games"], "book", {"1": {"points": [-3, 1.5, 1.5]}})
    assert adj[0][0] < base[0][0] and np.allclose(adj[1:], base[1:])


def test_build_mega_15_category_rules():
    r = build(_slate(), "book", category=15, n_slips=3)
    assert len(r["left_out"]) == 2 and len(r["slips"]) == 3
    s1 = r["slips"][0]
    p = r["probs"][r["keep"]]
    assert (s1 == p.argmax(1)).all()          # no forced draws: S1 is the favourites slip
    for s in r["slips"][1:]:
        assert 1 <= (s != s1).sum() <= 3
    assert r["set"]["P_any>=10"] >= r["per_slip"]["S1"]["P>=10"] - 0.5


def test_build_draws_option_still_available():
    r = build(_slate(), "book", category=15, n_slips=1, n_draws=3)
    assert (r["slips"][0] == 1).sum() == 3
