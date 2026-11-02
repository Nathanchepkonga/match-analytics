# Psychology Lab (new angle: the state of the people, and why a game is on the card)

Run 1 Dec 2026. Code: `src/match_context.py`, page `pages/8_Psychology_Lab.py`, tests `tests/test_match_context.py`.

## Angle 1: what a match means to each side
Pre-kickoff signals from league results only (no peeking, tested): stakes (title/drop pressure scaled by games
left), dead rubbers, rest days and games in the last 14/30 days, last-5 form against season form, losing streaks.
Each is tested on top of the closing price (44,775 matches, 2019-2026, fitted before July 2023, scored after).

**Result: none of the 8 signals beats the price** (largest |z| = 2.2, below the 3.0 bar for 8 tests; same on balanced games
and on all games). The market already prices rest, stakes and mood. Use them as context, not as an edge.
Limits: cup and European fatigue are not in league data; interviews, manager pressure and team news are not
measured and cannot be validated on history.

## Angle 2: why SportPesa picks a game
Already measured in `sportpesa_archive_study.md`: they pick games with no clear favourite (chosen favourites average 40%,
left-out games 51%; none above 58%). The odds inside the chosen games are well calibrated. The "trap" is the
selection, not mispricing.

## Live card
`live_context()` appends each upcoming game to the current season's results and reads its context (rest, stakes,
streaks). Covers E0, E1, F1, D1, I1, I2, SP1, SP2, B1, T1; other leagues return "league not covered".
Early in a season stakes saturate near 1.0, so only rest, streaks and dead rubbers are informative then.
