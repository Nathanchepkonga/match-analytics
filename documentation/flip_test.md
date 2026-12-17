# Can a losing slip be flipped into a winning one? (`src/flip_test.py`, run 17 Dec 2026)

**The idea (user, 17 Dec):** our slips get about 4 of 17 right, so the other 13 picks are wrong. Flip those and get about 12 right.

**Why it can't work:** a football game has three outcomes, so a wrong pick leaves two. Knowing a pick is wrong does not say which of the other two happens. Choosing between them is the same problem as the original pick.

## SportPesa's own Mega cards
Data: the archive matched to closing odds, 44 cards where all 17 games are priced, and 2,400 priced games in all.

| Method | Mean correct of 17 | Range |
|---|---|---|
| Favourite on every game | 6.9 | 2-12 |
| 2nd choice on every game | 5.1 | 1-9 |
| 3rd choice (longest odds) on every game | 5.1 | 1-11 |
| Draw on every game | 5.4 | 1-9 |
| Flip: on every game, one of the two outcomes the favourite slip did not pick | 4.5 | 1-9 |
| Oracle flip: told exactly which favourite picks lose, switch only those to the 2nd choice | 12.0 | 6-16 |

- Every flipped version scores less than the favourites slip.
- The only way to reach about 12 is the oracle, which already knows which picks are wrong. Knowing that is the whole problem.

## The user's recorded slips (114 slips on 10 slates with results)
- **Average:** 5.64 correct of 14.1 played, a 40.3% hit rate. The odds of the picks said 38.5%, so the slips scored slightly above the odds, not backwards.
- **Worst week:** 29 Nov (average 3.0 of 15).
- **Not recorded:** results for 1, 5, 9 and 12 Dec, so those weeks are not scored.
- **Wrong picks (959) by outcome:** draw 28%, home win 27%, away win 45%.

## Forced draws
Draws cost more than they cover.
- **Where the slips picked a draw:** across 63 distinct games, the draw happened 27% of the time and the favourite won 41%.
- **Average correct by draws per slip:** 6.2 with 0 draws (25 slips), 5.6 with 3 draws (45 slips), 4.5 with 2 draws (12 slips).
- **Cost:** the draw rule (R24, 2-5 draws per slip) costs about 0.14 correct per forced draw.
- **Outcome:** the user dropped R24 on 17 Dec 2026. Slip 1 is now the favourite on every game, and there is no draw quota (`src/card_builder.py` defaults to `--draws 0`).
