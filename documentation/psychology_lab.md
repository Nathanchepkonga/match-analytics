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

## Late news vs the closing price (`src/news_move.py`, run 1 Dec 2026)
No historical lineup or injury feed exists in the repo or on football-data, so the move from the pre-match price
(Avg) to the closing price (AvgC) stands in for late news: lineups and injuries land in the last hours.
53,270 league matches, 2019-2026.
- Closing beats opening by 35 points of log-loss x10^-4 (1.0026 to 0.9990). Late information is real but small.
- After a move, the closing price is almost efficient. Moved toward a side by 3 points or more: actual win rate is
  +1.4 points above the closing price on all games (z = 3.4, n = 12,911) and +1.6 on balanced games (z = 2.6, n = 5,992),
  positive in 6 of 7 seasons. A mild under-reaction. It is the same size as typical bookmaker margin on average odds,
  so it is not shown to be tradable. Draws did not move (29.1% actual vs 28.9% priced).
- Timing blocks use on a jackpot: the card locks before the closing move happens, so the move cannot be used to pick.
- Ledger check (card-time price vs closing, 60 matched games, 49 on SportPesa's own prices): card-time log-loss 1.051 vs
  closing 1.056, favourites right 48.3% both. Too few games, and mixed price sources, to conclude anything.
- Named news adjustments exist for only 2 cards (adjustments.json, about 4 games): too few to test.
To test lineups and injuries directly we need a dated news feed (confirmed XI, absences) joined to opening prices.

## Shot numbers vs the closing price (`src/shot_signals.py`, run 8 Dec 2026)
Question: when a team's results and shot numbers disagree (for example Napoli 9th with 62% of the shots on target in
their games, or Granada 3rd with 42%), is the price missing something? 49,641 league matches with shots and closing
prices, 2019-2026; same GLM-with-price-offset design, trained before July 2023.
- Shots-on-target share difference: all games, home win z = 5.1 and held-out gain 3.4 x10^-4; away win z = -3.8,
  gain 2.3. Real but tiny (about 1 point of win chance per standard deviation).
- Balanced games (favourite at 47% or less, i.e. jackpot games): nothing (z 0.5 and 0.2, held-out gain negative).
- "Hot or cold" finishing and goalkeeping (goals per shot on target plus save share): nothing anywhere.
Conclusion: on jackpot-type games the price already follows the shots. A table-vs-price disagreement that matches the
shot numbers is not a mispricing.
