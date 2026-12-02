# Open-market card, Wed 2 Dec 2026: what the 1X2 prices imply (model, NOT bookmaker prices)

Poisson goals model fitted to each game's margin-removed 1X2, recalibrated on matches since July 2023 (src/open_market.py). Fair odds = 1 / chance. Take a market only if the bookmaker's actual price is above fair odds. Cup games (Como, both DFB-Pokal ties, Dundee v Celtic) may be rotated.

| n | match | t | margin | fair 1 | fair X | fair 2 | goals | over 1.5 | over 2.5 | over 3.5 | btts yes | home to score | away to score | double 1X | double X2 | double 12 | scores |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Chelsea v Crystal Palace | 22:30 | 3% | 60% | 21% | 19% | 3.31 | 84% | 64% | 42% | 61% | 89% | 67% | 81% | 40% | 79% | 2-1 (10%) 1-1 (9%) 2-0 (9%) |
| 2 | Bournemouth v Brighton | 23:15 | 3% | 44% | 27% | 29% | 2.77 | 76% | 52% | 30% | 56% | 79% | 70% | 71% | 56% | 73% | 1-1 (12%) 1-0 (10%) 2-1 (9%) |
| 3 | Aston Villa v Everton | 23:15 | 3% | 49% | 26% | 25% | 2.77 | 76% | 52% | 30% | 55% | 81% | 66% | 75% | 51% | 74% | 1-1 (11%) 1-0 (11%) 2-1 (10%) |
| 4 | Brentford v Arsenal | 23:15 | 3% | 25% | 26% | 49% | 2.83 | 77% | 54% | 31% | 56% | 68% | 82% | 51% | 75% | 74% | 1-1 (11%) 0-1 (10%) 1-2 (10%) |
| 5 | Newcastle v Man Utd | 23:15 | 3% | 40% | 25% | 35% | 3.13 | 82% | 60% | 38% | 63% | 80% | 78% | 65% | 60% | 75% | 1-1 (11%) 2-1 (9%) 1-2 (8%) |
| 6 | Man City v Leeds | 22:30 | 3% | 59% | 23% | 19% | 3.13 | 82% | 60% | 38% | 59% | 87% | 65% | 81% | 41% | 77% | 2-1 (10%) 1-1 (10%) 2-0 (9%) |
| 7 | Hull City v Nottm Forest | 22:30 | 3% | 24% | 27% | 49% | 2.67 | 75% | 50% | 28% | 53% | 64% | 81% | 51% | 76% | 73% | 1-1 (12%) 0-1 (11%) 1-2 (10%) |
| 8 | Liverpool v Sunderland | 22:30 | 3% | 74% | 16% | 10% | 3.46 | 86% | 67% | 46% | 55% | 93% | 56% | 90% | 26% | 84% | 2-0 (11%) 3-0 (10%) 2-1 (9%) |
| 9 | Real Sociedad v Real Madrid | 21:00 | 3% | 15% | 17% | 68% | 4.14 | 92% | 78% | 59% | 70% | 73% | 94% | 32% | 85% | 83% | 1-2 (8%) 1-3 (8%) 0-2 (6%) |
| 10 | Barcelona v Atletico Madrid | 23:30 | 3% | 68% | 17% | 15% | 3.98 | 91% | 76% | 56% | 68% | 94% | 70% | 85% | 32% | 83% | 2-1 (9%) 3-1 (8%) 2-0 (7%) |
| 11 | Como v Cremonese | 23:00 | 5% | 80% | 13% | 7% | 3.96 | 91% | 76% | 56% | 58% | 96% | 57% | 93% | 20% | 87% | 3-0 (10%) 2-0 (9%) 3-1 (8%) |
| 12 | Eintracht Fr v Dortmund | 22:45 | 4% | 30% | 24% | 46% | 3.27 | 84% | 63% | 41% | 65% | 76% | 84% | 54% | 70% | 76% | 1-1 (10%) 1-2 (9%) 2-1 (7%) |
| 13 | Bochum v Augsburg | 22:45 | 4% | 29% | 25% | 46% | 3.03 | 81% | 58% | 36% | 61% | 73% | 82% | 54% | 71% | 75% | 1-1 (11%) 1-2 (9%) 0-1 (8%) |
| 14 | Dundee Fc v Celtic | 22:45 | 4% | 13% | 18% | 70% | 3.52 | 87% | 68% | 47% | 60% | 62% | 92% | 30% | 87% | 82% | 0-2 (10%) 1-2 (9%) 0-3 (8%) |
