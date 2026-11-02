# Pool backtest: which slip structure earns the most from real SportPesa payouts (12 Nov 2026)

`python -m src.pool_backtest`. For every Mega archive card with closing odds for at least 13 played games:
- **Slips:** one KSh 99 slip per strategy and category. A category of k games uses the k games with the clearest favourite.
- **Payout:** each slip is paid what SportPesa actually paid per winner for the tier it reached, or the whole tier pool when nobody won it.
- **Odds:** closing odds, margin removed.

**Pooled return per KSh 99, all categories:**

| Strategy | Return per KSh 99 | 95% range (bootstrap over cards) |
|---|---|---|
| Favourites | 41 | 5-90 |
| + 1 draw | 66 | 13-145 |
| **+ 2 draws** | **102** | 15-237 |
| **+ 3 draws** | **89** | 14-186 |
| + 4 draws | 81 | 14-167 |
| + 5 draws | 44 | 7-97 |
| Crowd-avoiding picks (lam 0.5 / 1.0) | 0 | never won |

Draws go on the games where the draw price is closest to the favourite.

**15-game category:** favourites 97, 2 draws 172, 3 draws 159 per KSh 99 (107 cards).

**Against favourites:**
- 3 draws earned more on 6 cards and less on 2. The bootstrap gives it a 91% chance of being better than favourites (2 draws: 85%).
- Without each strategy's single best card: favourites 22, 2 draws 46, 3 draws 57 per KSh 99.

**Reading.**
- Draws cost hit rate (about 30% v 41% for the favourite), but the crowd under-plays them. So a winning ticket with 2-3 draws is split fewer ways and pays more.
- This reverses the earlier hit-rate-only advice that forced draws cost money; in payout terms, 2-3 draws do better.
- Not profitable: no strategy returns KSh 99 or more without its best one or two cards, and the wins are few (6-7 per strategy).
- Exploratory: six structures were tried, so the best one's lead is flattered. Re-test as cards are added (roadmap Q12).
