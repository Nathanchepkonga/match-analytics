"""Psychology Lab: what a match means to the people playing it, and why a bookmaker put it on the card.

Two angles, both checked against the closing price rather than trusted:
  1. State of the teams: stakes, rest and congestion, mood. Does any of it beat the odds?
  2. Selection: how a card's games look next to the games SportPesa leaves out.
"""
import glob
import json
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.append(str(Path(__file__).parent.parent))

from src import styling
from src.jackpot_ledger import devig

styling.setup_page("Psychology Lab")
st.title("Psychology Lab")
st.caption("What the match means to the players, and why this match is on the card. "
           "Every signal is tested against the closing price before it is believed.")

LEDGERS = sorted(glob.glob(str(Path(__file__).parent.parent / "data" / "jackpot_ledger" / "*.json")), reverse=True)
tab_state, tab_pick, tab_live = st.tabs(["Does psychology beat the price?", "Why is this match on the card?",
                                         "Live card: state of the teams"])


@st.cache_data(show_spinner="Building context for ~45,000 matches...")
def _signal_table() -> pd.DataFrame:
    from src.draw_factors import load_matches
    from src.match_context import add_context, prepare, test_signals
    m = load_matches()
    m["season"] = m["season"].astype(str)
    return test_signals(prepare(add_context(m)))


def _card(path: str) -> pd.DataFrame:
    d = json.load(open(path))
    rows = []
    for g in d.get("games", []):
        odds = g.get("odds")
        if not odds or len(odds) != 3:
            continue
        p = devig(odds)
        rows.append({"n": g["n"], "league": g.get("league"), "home": g["home"], "away": g["away"],
                     "kickoff": g.get("kickoff", ""), "pH": p[0], "pD": p[1], "pA": p[2],
                     "fav_p": max(p), "fav_side": "Home" if p[0] >= p[2] else "Away"})
    return pd.DataFrame(rows)


with tab_state:
    st.markdown("**Signals:** how alive the title/drop is for each side (stakes), days of rest, "
                "recent form against season form (mood), losing streaks. Each is added on top of the "
                "closing price for balanced games (favourite at most 47%), fitted on matches before "
                "July 2023 and scored after.")
    try:
        tbl = _signal_table()
        st.dataframe(tbl.round(3), use_container_width=True, hide_index=True)
        if tbl["significant"].any():
            st.success("At least one signal adds information beyond the price (|z| > 3).")
        else:
            st.info("No signal beats the price after correcting for testing 8 ideas. "
                    "The market already prices rest, stakes and mood; treat them as context, not an edge.")
    except Exception as e:  # missing CSVs
        st.warning(f"Needs the football-data history (python -c 'from src.draw_study import download; download()'). {e}")
    st.caption("Limits: league games only (cup and European fatigue are invisible); table-maths stakes, "
               "not interviews or team news.")

with tab_pick:
    if not LEDGERS:
        st.info("No ledger cards found.")
    else:
        path = st.selectbox("Card", LEDGERS, format_func=lambda p: Path(p).stem, key="pick")
        c = _card(path)
        if c.empty:
            st.info("This card has no odds.")
        else:
            c["looks_picked"] = c["fav_p"] <= 0.47
            c["selection_read"] = c.apply(lambda r: "no clear favourite" if r["fav_p"] <= 0.40 else
                                          ("balanced" if r["fav_p"] <= 0.47 else "stronger favourite than usual"), axis=1)
            st.metric("Average favourite chance on this card", f"{c['fav_p'].mean():.1%}",
                      help="Archive study: chosen games average 40.2%; the games left out average 50.6%.")
            st.metric("Games at or under 47% favourite", f"{int(c['looks_picked'].sum())} of {len(c)}")
            st.dataframe(c.assign(pH=c.pH.round(3), pD=c.pD.round(3), pA=c.pA.round(3), fav_p=c.fav_p.round(3)),
                         use_container_width=True, hide_index=True)
            st.caption("Why games are picked: SportPesa favours matches where nobody is likely to win "
                       "(90% of chosen favourites sit between 35% and 47%; none above 58%). "
                       "That, not mispriced odds, is what holds a favourites slip to about 7 of 17. "
                       "See documentation/sportpesa_archive_study.md.")

with tab_live:
    if not LEDGERS:
        st.info("No ledger cards found.")
    else:
        path = st.selectbox("Card", LEDGERS, format_func=lambda p: Path(p).stem, key="live")
        d = json.load(open(path))
        fx = pd.DataFrame([{"n": g["n"], "home": g["home"], "away": g["away"],
                            "date": str(g.get("kickoff", ""))[:10]} for g in d.get("games", []) if g.get("kickoff")])
        live_dir = Path(__file__).parent.parent / "data" / "football_data_live"
        if st.button("Download this season's results (football-data.co.uk)"):
            from src.match_context import download_live
            download_live(["E0", "E1", "F1", "D1", "I1", "I2", "SP1", "SP2", "B1", "T1"])
        if not fx.empty and any(live_dir.glob("*.csv")):
            from src.match_context import describe, live_context
            ctx = live_context(fx)
            ctx["read"] = [describe(r) if r["matched"] else "league not covered" for _, r in ctx.iterrows()]
            cols = ["n", "home", "away", "h_rest", "a_rest", "h_g14", "a_g14", "h_stakes", "a_stakes", "read"]
            st.dataframe(ctx[[c for c in cols if c in ctx]].round(2), use_container_width=True, hide_index=True)
            st.caption("Early in a season almost every team is still 'alive', so stakes saturate near 1.0 "
                       "and the read only flags rest, streaks and dead rubbers.")
        else:
            st.info("Download the current season to see rest, stakes and streaks for this card.")
