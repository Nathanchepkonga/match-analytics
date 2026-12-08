# Profiler, games 1-6, slate 2026-12-12 (card: data/jackpot_ledger/2026-12-12.json)

Captured: Tue 2026-12-08. DATA ONLY, no picks. Kickoffs are as on the card (EAT = UTC+3); local time is given for reference.

## Source key
- **CSV-live** = /home/user/match-analytics/data/football_data_live/{E0,I1,F1,F2}_2627.csv. League games only, last dated 6 Dec (E0, F1) and 7 Dec (I1, F2). Every table, form line, home/away split and streak below was computed by me from these files. Table order is points, then goal difference, then goals for. For level points on the official table the real tiebreaks (head-to-head in Serie A, for example) may differ.
- **CSV-hist** = /home/user/match-analytics/data/football_data/*_1920 to *_2526.csv (Football-Data.co.uk league files). All head-to-head below comes from these, so it is **league meetings only**. Cup and European meetings are not covered.
- **WEB** = WebSearch result snippets from 8 Dec. These are used only for cup and European games, kickoff dates, and the Carabao Cup. WebFetch is blocked for uefa.com and footballwebpages.co.uk. The WebSearch budget ran out part-way, so some cup and European checks (Lille, Nice, Metz, Reims, Lorient, Lens dates) were never done. Each WEB item is labelled with how far it was checked. No WEB item was confirmed against a second source or a results page unless I say so.

## Things that apply to the whole batch
1. **Weather: NOT FOUND for all six games.** Open-Meteo and wttr.in are blocked by the proxy (HTTP 403). The WebSearch queries returned no dated forecast for any of these cities. One undated page ("London's weather forecast for December 12: mainly sunny but very windy", theweathernetwork.com) is probably for another year. I am not using it. No flag can be set. Each match shows weather = null.
2. **Game 3, Metz v Reims, is a Ligue 2 match, not Ligue 1.** The card labels it France Ligue 1. Both clubs are in F2_2627.csv, and neither is in F1_2627.csv. Metz went down from Ligue 1 after 2025-26 (they are in F1_2526 but not F2_2526). Reims were in Ligue 2 in 2025-26 (F2_2526). Ligue 2 table positions and form are used below.
3. **Ligue 1 has 18 clubs this season** (F1_2627 has 18 teams; the clubs have played 13 each, so 21 games remain). Premier League and Serie A have 20 clubs and 14 games played each, so 24 remain. Ligue 2 has 18 clubs and 14 played, so 20 remain. Le Mans, Troyes and Paris FC appear in F1_2627.csv.
4. **Early-season flag (rule R2):** 13 to 14 games played everywhere, so the tables are past the 6-game threshold.
5. **Promotion, relegation and play-off rules were not verified from a dated current source.** Only points gaps to specific table positions are given. Slots are the usual ones for these leagues, assumed and unconfirmed: Premier League bottom 3 relegated, Serie A bottom 3, Ligue 1 bottom 2 or 3, Ligue 2 top 2 promoted. Check before using for motivation.
6. Cup and European fixtures near the games, as found by WEB (single-source, unverified):
   - Sunderland play Europa League away at Milan on Thu 10 Dec, three days before the Forest game. Sunderland also have a Carabao Cup quarter-final v Crystal Palace in the week of 14 Dec.
   - Lens play Champions League at home to Bodo/Glimt on Tue 9 Dec, three days before the Nice game.
   - Coupe de France round of 32 is 19-21 Dec (WEB, FFF/Soccerway snippets).

## Summary table (official order)

| # | Match (local KO) | H2H, home view (league, last 5) | Weather | Position (pts, GP) and table gaps | Form L5, newest first (league only unless noted) |
|---|---|---|---|---|---|
| 1 | Fulham v Brentford, Sat 12 Dec 18:00 EAT (15:00 London) | W3 D2 L0. Home meetings in those 5: W2 (3-1, 2-1). All 5 are PL, latest 18 Apr 2026 | not found | Fulham 16th, 13 pts, 14 GP, GD -3. Brentford 6th, 22 pts, 14 GP, GD +13. Home table: Fulham 19th of 20, Brentford 4th. Away table: Fulham 11th, Brentford 12th | Fulham D D L D D (winless in 6, last win 24 Oct at Coventry). Brentford D D W W L |
| 2 | Lecce v Sassuolo, Sat 12 Dec 20:00 EAT (18:00 Lecce) | Lecce W2 D2 L1. No Lecce home win in the 4 home meetings in the data (2-2, 0-1, 1-1, 0-0). Two meetings are over 3 years old | not found | Lecce 15th, 13 pts, 14 GP, GD -13. Sassuolo 18th, 9 pts, 14 GP, GD -16. Home table: Lecce 20th of 20, Sassuolo 14th. Away table: Lecce 7th, Sassuolo 18th | Lecce W L L D L. Sassuolo L D L L L (winless in 10, last win 13 Sep) |
| 3 | Metz v Reims, Sat 12 Dec 22:00 EAT (20:00 Metz). **LIGUE 2** | Metz W1 D3 L1. All 5 are Ligue 1 and all over 2.7 years old (latest 17 Mar 2024), 3 over 3 years. They were in different divisions after that | not found | Metz 5th, 23 pts, 14 GP, GD +5. Reims 4th, 24 pts, 14 GP, GD +9. 18 teams. Home table: Metz 4th, Reims 5th. Away table: Metz 8th, Reims 5th | Metz W W W L D. Reims W L L W D. Coupe de France games, if any, not checked |
| 4 | Nice v Lens, Sat 12 Dec 22:45 EAT (20:45 Nice) | Nice W2 D2 L1. At Nice in those 5: D, W | not found | Nice 8th, 20 pts, 13 GP, GD +4. Lens 11th, 17 pts, 13 GP, GD +4. 18 teams. Home table: Nice 3rd, Lens 10th. Away table: Nice 11th, Lens 8th | Nice L W L W W. Lens L W D L L, with a CL game in between, see block |
| 5 | Sunderland v Nottingham Forest, Sun 13 Dec 17:00 EAT (14:00 Sunderland) | Only 2 meetings in the data window (2019-20 on): Sunderland W1 L1. Latest 24 Apr 2026, Sunderland 0-5 Forest | not found | Sunderland 18th, 12 pts, 14 GP, GD -11. Forest 15th, 14 pts, 14 GP, GD -5. Home table: Sunderland 18th, Forest 15th. Away table: Sunderland 16th, Forest 14th | Sunderland W L L D W (league). With Europa League: W L L D(EL) D. Forest D D W L W |
| 6 | Lorient v Lille, Sun 13 Dec 17:00 EAT (15:00 Lorient) | Lorient W1 D1 L3. One meeting over 3 years old. Latest meeting 8 Mar 2026 | not found | Lorient 10th, 19 pts, 13 GP, GD +1. Lille 6th, 22 pts, 13 GP, GD +5. 18 teams. Home table: Lorient 13th, Lille 8th. Away table: Lorient 4th, Lille 6th | Lorient W L D W L. Lille D L L W W. European and cup games not checked |

---

## Game 1: Fulham v Brentford (Premier League)
**Kickoff:** Sat 12 Dec 18:00 EAT = 15:00 GMT, Craven Cottage. The kickoff date and time match the card (WEB snippet, "Saturday 12 December, 3pm GMT"). This is a single listing and I did not open it.

**Weather:** not found (see above). Stadium coordinates were not looked up since no forecast source worked.

**H2H (CSV-hist E0, league only):**

| Date | Venue | Score | Fulham view |
|---|---|---|---|
| 18 Apr 2026 | Brentford | Brentford 0-0 Fulham | D |
| 20 Sep 2025 | Fulham | Fulham 3-1 Brentford | W |
| 18 May 2025 | Brentford | Brentford 2-3 Fulham | W |
| 4 Nov 2024 | Fulham | Fulham 2-1 Brentford | W |
| 4 May 2024 | Brentford | Brentford 0-0 Fulham | D |

- Fulham W3 D2 L0. At Craven Cottage in the data (8 meetings back to Aug 2022): W3 L1 (Aug 2022 3-2 W, Aug 2023 0-3 L, Nov 2024 W, Sep 2025 W).
- WEB cross-check: the 4 most recent results match what WebSearch returned (sportsmole, 11v11 snippets). The 18 Apr 2026 0-0 was quoted from 11v11 in the same snippet. All same division. Nothing is older than 3 years.

**Position (CSV-live E0, 14 played, 24 left):**
- Fulham 16th, 13 pts, 2W 7D 5L, GF 15 GA 18. 1 pt above 18th Sunderland (12) and 1 above 17th Ipswich (12).
- Brentford 6th, 22 pts, 5W 7D 2L, GF 26 GA 13. Chelsea and Bournemouth are also on 22 (GD +3 each, against Brentford's +13). 2 pts behind 4th Brighton (24). 9 behind leader Arsenal (31).
- Home-only: Fulham 6 played, 1W 2D 3L, GF 8 GA 10 (5 pts), ranked 19th of 20. Brentford 8 home games, 15 pts, GF 16 GA 5, ranked 4th.
- Away-only: Fulham 8 played, 8 pts, GF 7 GA 8, ranked 11th. Brentford 6 played, 7 pts, GF 10 GA 8, ranked 12th.

**Form (CSV-live):**
- Fulham, last 5: 6 Dec Everton (A) 2-2 D; 3 Dec Tottenham (A) 1-1 D; 29 Nov Bournemouth (H) 1-2 L; 21 Nov Man City (A) 1-1 D; 7 Nov Newcastle (H) 1-1 D. No cup or European games in that window. Fulham's Carabao Cup loss at home to Crystal Palace was 28 Oct, 0-1 (WEB, single snippet), before the window. Gap between 7 Nov and 21 Nov is the international break.
- Brentford, last 5: 5 Dec Man City (H) 1-1 D; 2 Dec Arsenal (H) 1-1 D; 28 Nov Man United (A) 4-0 W; 23 Nov Everton (H) 4-0 W; 8 Nov Brighton (A) 0-2 L. Their Carabao Cup exit was 3-2 away at Sunderland on 28 Oct (WEB, single snippet), before the window.
- Fulham last 5 at home: L D W D L (29 Nov Bournemouth 1-2; 7 Nov Newcastle 1-1; 17 Oct Hull 1-0; 20 Sep Man United 1-1; 5 Sep Crystal Palace 2-3).
- Brentford last 5 away: W L D D D (28 Nov Man United 4-0; 8 Nov Brighton 0-2; 25 Oct Hull 1-1; 10 Oct Aston Villa 2-2; 12 Sep Bournemouth 2-2).

**Surprising:**
- Fulham: 2 wins and 7 draws in 14. Winless in 6 (5 D, 1 L). The last win was 24 Oct at Coventry, 1-0. They have scored in each of their last 10 league games and conceded in each of the last 6 (the 3 clean sheets are earlier). Home 1W 2D 3L with 8 GF 10 GA. 5 of 6 home games had both teams scoring. Home goals per game: 3.0 (18 in 6).
- Brentford: 26 GF, the most among the 12 clubs in this batch. 5 clean sheets. No defeat in their last 4 league games (D D W W). Home 8 games, 4W 3D 1L, 16 GF 5 GA. Away 1W 4D 1L, with 4 draws in 6.
- Brentford's draws: 7 of 14.

---

## Game 2: Lecce v Sassuolo (Serie A)
**Kickoff:** Sat 12 Dec 20:00 EAT = 18:00 Italy. Not checked against a separate fixture list.

**Weather:** not found.

**H2H (CSV-hist I1, league only):**

| Date | Venue | Score | Lecce view |
|---|---|---|---|
| 17 May 2026 | Sassuolo | Sassuolo 2-3 Lecce | W |
| 18 Oct 2025 | Lecce | Lecce 0-0 Sassuolo | D |
| 21 Apr 2024 | Sassuolo | Sassuolo 0-3 Lecce | W |
| 6 Oct 2023 | Lecce | Lecce 1-1 Sassuolo | D (older than 3 years) |
| 25 Feb 2023 | Lecce | Lecce 0-1 Sassuolo | L (older than 3 years) |

- Lecce W2 D2 L1. At Lecce: D, D, L in these five, plus a 2-2 in Nov 2019. No home win for Lecce in the 4 home meetings in the data. Sassuolo were in a different division in 2024-25 (no meeting that season). Goals per game in the 5: 2.2.

**Position (CSV-live I1, 14 played, 24 left):**
- Lecce 15th, 13 pts, 4W 1D 9L, GF 14 GA 27, GD -13. 3 pts above 17th Venezia (10) and 4 above 18th Sassuolo (9).
- Sassuolo 18th, 9 pts, 2W 3D 9L, GF 17 GA 33, GD -16. Level on points and goal difference with Udinese (19th); I ranked Sassuolo ahead on goals for (17 against 14), but the official order would use head-to-head. 1 pt below 17th Venezia (10). Parma (20th) have 8.
- Home-only: Lecce 6 played, 1W 0D 5L, 3 pts, GF 6 GA 14, ranked 20th of 20. Sassuolo 7 home games, 8 pts, ranked 14th.
- Away-only: Lecce 8 played, 10 pts, GF 8 GA 13, ranked 7th. Sassuolo 7 played, 1 pt (0W 1D 6L), GF 7 GA 17, ranked 18th.

**Form (CSV-live):**
- Lecce, last 5: 5 Dec Napoli (A) 1-0 W; 30 Nov Atalanta (H) 1-2 L; 21 Nov Lazio (A) 0-3 L; 7 Nov Torino (A) 1-1 D; 1 Nov Genoa (H) 1-2 L.
- Sassuolo, last 5: 7 Dec Venezia (A) 1-2 L; 29 Nov Napoli (H) 0-0 D; 22 Nov Genoa (H) 0-2 L; 7 Nov Roma (A) 0-3 L; 2 Nov Fiorentina (H) 2-4 L.
- Lecce last 5 at home: L L L L W (30 Nov Atalanta 1-2; 1 Nov Genoa 1-2; 25 Oct Juventus 0-2; 11 Oct Bologna 1-2; 13 Sep Monza 3-2).
- Sassuolo last 5 away: L L L L L (7 Dec Venezia 1-2; 7 Nov Roma 0-3; 24 Oct Como 0-2; 16 Oct Frosinone 2-4; 18 Sep Monza 1-2).
- No cup or European games in either window (checked only by the absence of midweek league gaps; not verified).

**Surprising:**
- Lecce at home: 1 win in 6, no clean sheet at home, 0 draws, 5 losses (GF 6, GA 14). 5 of 6 home games had over 2.5 goals. Away: 3W 1D 4L (10 pts). The one home win was Monza 3-2 on 13 Sep; the 5 home defeats all came since.
- Sassuolo: winless in 10 (last win 13 Sep, 3-2 v Juventus). 7 losses in the last 8. Lost all of their last 5 away league games, and 6 of 7 away overall; the one away point was the 2-2 draw at Bologna on 6 Sep. Goals conceded 33 in 14, an average of 2.4 per game. Average goals per game is 3.57, the highest of any team in this batch; 10 of 14 games were over 2.5. Only 1 clean sheet this season. Sassuolo's last 5: all 5 had GA of 2 or more except the 0-0.
- Goals per game in Lecce matches: 2.9 (9 of 14 over 2.5). Sassuolo: 3.6 (10 of 14).

---

## Game 3: Metz v Reims (LIGUE 2, not Ligue 1)
**Kickoff:** Sat 12 Dec 22:00 EAT = 20:00 France. Not checked against a separate fixture list.

**Weather:** not found.

**Competition note:** the card says "France Ligue 1". Both clubs are in F2_2627.csv (Ligue 2). Metz were relegated from Ligue 1 after 2025-26 (CSV-hist: F1_2526 has Metz, F2_2526 does not). Reims were in Ligue 2 in 2025-26 (F2_2526 has Reims, F1_2526 does not). Treat Ligue 2 as the division.

**H2H (CSV-hist F1, league only; the clubs have not been in the same division since 2023-24):**

| Date | Venue | Score | Metz view |
|---|---|---|---|
| 17 Mar 2024 | Reims | Reims 2-1 Metz | L (older than 2.7 years) |
| 3 Sep 2023 | Metz | Metz 2-2 Reims | D (over 3 years) |
| 16 Jan 2022 | Reims | Reims 0-1 Metz | W (over 3 years) |
| 22 Aug 2021 | Metz | Metz 1-1 Reims | D (over 3 years) |
| 18 Apr 2021 | Reims | Reims 0-0 Metz | D (over 3 years) |

- Metz W1 D3 L1. At Metz in these five: D, D. Rule R4 applies: the meetings are old and the squads have changed. No Ligue 2 meeting exists yet this season (neither CSV has one), so the reverse fixture is still to come. Coupe de France meetings were not checked.

**Position (CSV-live F2, 14 played, 20 left, 18 teams):**
- Reims 4th, 24 pts, 6W 6D 2L, GF 25 GA 16, GD +9. 5 pts behind 2nd Nancy (29) and 8 behind leader St Etienne (32). 1 behind 3rd Montpellier (25). 3 above 6th Dunkerque (21).
- Metz 5th, 23 pts, 6W 5D 3L, GF 25 GA 20, GD +5. 6 pts behind 2nd Nancy. 2 behind 3rd Montpellier. 2 above 6th Dunkerque.
- Home-only: Metz 7 played, 4W 2D 1L, 14 pts, GF 15 GA 11, ranked 4th. Reims 7 home games, 12 pts, GF 15 GA 10, ranked 5th.
- Away-only: Metz 7 played, 9 pts, GF 10 GA 9, ranked 8th. Reims 7 played, 3W 3D 1L, 12 pts, GF 10 GA 6, ranked 5th.
- Promotion and play-off format for Ligue 2 not verified from a dated source.

**Form (CSV-live; league only, Coupe de France not checked):**
- Metz, last 5: 4 Dec Clermont (A) 3-0 W; 20 Nov Boulogne (H) 2-1 W; 6 Nov Montpellier (A) 3-2 W; 30 Oct Pau FC (H) 1-3 L; 23 Oct Dunkerque (A) 1-1 D. Gaps between league games: 6 Nov to 20 Nov and 20 Nov to 4 Dec are each 14 days. This could be the international break and/or cup games; I could not check.
- Reims, last 5: 7 Dec Rodez (A) 1-0 W; 21 Nov St Etienne (H) 0-1 L; 6 Nov Grenoble (A) 2-3 L; 2 Nov Sochaux (H) 2-0 W; 26 Oct Boulogne (A) 1-1 D. Gap between 6 Nov and 21 Nov (15 days) and between 21 Nov and 7 Dec (16 days) also unexplained.
- Metz last 5 at home: W L W D W (20 Nov Boulogne 2-1; 30 Oct Pau 1-3; 17 Oct Sochaux 3-2; 19 Sep St Etienne 2-2; 5 Sep Rodez 4-1).
- Reims last 5 away: W L D D W (7 Dec Rodez 1-0; 6 Nov Grenoble 2-3; 26 Oct Boulogne 1-1; 10 Oct Nantes 0-0; 11 Sep Nancy 2-1).

**Surprising:**
- Metz: 3.2 goals per game; 9 of 14 over 2.5; both teams scored in 11 of 14. Scored in each of their last 8 league games. 3 straight league wins (2 of them away). Home: 4W 2D 1L, no home clean sheet, 0 home games without scoring.
- Reims: 4 clean sheets in 14 (3 of them away, in 7 away games), 3 games without scoring. Away GA is 6 in 7. Reims lost 0-1 at home to St Etienne on 21 Nov (one of their 3 games without scoring).
- Neither team has played the other in the league this season.

---

## Game 4: Nice v Lens (Ligue 1)
**Kickoff:** Sat 12 Dec 22:45 EAT = 20:45 France. Not checked against a separate fixture list.

**Weather:** not found.

**H2H (CSV-hist F1, league only):**

| Date | Venue | Score | Nice view |
|---|---|---|---|
| 2 May 2026 | Nice | Nice 1-1 Lens | D |
| 14 Dec 2025 | Lens | Lens 2-0 Nice | L |
| 8 Feb 2025 | Nice | Nice 2-0 Lens | W |
| 28 Sep 2024 | Lens | Lens 0-0 Nice | D |
| 16 Mar 2024 | Lens | Lens 1-3 Nice | W |

- Nice W2 D2 L1. At Nice in these five: D, W. Older home meetings: Dec 2023 Nice 2-0 W, Dec 2022 Nice 0-0 D. No Nice home loss to Lens in the 4 home meetings in the data (Dec 2022 onward). Goals per game in the 5: 2.0 (10 goals in 5).

**Position (CSV-live F1, 13 played, 21 left, 18 teams):**
- Nice 8th, 20 pts, 6W 2D 5L, GF 21 GA 17, GD +4. Level on points with Rennes (9th, GD 0). 2 pts behind 6th Lille (22).
- Lens 11th, 17 pts, 5W 2D 6L, GF 23 GA 19, GD +4. Level on points with Toulouse (12th, GD 0). 3 pts behind Nice. 6 above 16th Troyes (11).
- Home-only: Nice 7 played, 4W 2D 1L, 14 pts, GF 16 GA 9, ranked 3rd. Lens 7 home games, 10 pts, ranked 10th.
- Away-only: Nice 6 played, 6 pts, GF 5 GA 8, ranked 11th. Lens 6 played, 2W 1D 3L, 7 pts, GF 12 GA 10, ranked 8th.

**Form (CSV-live):**
- Nice, last 5: 6 Dec Marseille (A) 0-1 L; 28 Nov Troyes (H) 4-1 W; 21 Nov Paris SG (H) 2-3 L; 8 Nov Angers (A) 2-0 W; 30 Oct Rennes (H) 5-2 W. European games for Nice 2026-27 were **not checked**. The league schedule shows no midweek league gap that needs explaining.
- Lens, last 5 league: 5 Dec Le Havre (H) 0-1 L; 28 Nov Angers (A) 5-2 W; 21 Nov Toulouse (H) 1-1 D; 8 Nov Marseille (H) 1-2 L; 30 Oct Lille (A) 0-1 L.
- **Lens Champions League, WEB, single UEFA-sourced snippet, dates mostly unverified:** the league-phase results listed were W 3-2 at Slavia Praha (10 Sep), L 0-2 at home to Sporting CP, L 0-3 at Club Brugge, L 1-9 at home to Como, L 1-3 at Leipzig (24 Nov). Only the Leipzig game's date (24 Nov) and the first game's date were given. The dates of the Sporting, Brugge and Como games were not given, so I cannot say whether one of them falls between 8 Nov and 21 Nov. If the 24 Nov Leipzig game counts, Lens' last 5 in all competitions would be: 5 Dec L 0-1, 28 Nov W 5-2, 24 Nov L 1-3 (CL, away), 21 Nov D 1-1, 8 Nov L 1-2. Next CL game: home to Bodo/Glimt on Tue 9 Dec (WEB, same snippet).
- Nice last 5 at home: W L W W W (28 Nov Troyes 4-1; 21 Nov PSG 2-3; 30 Oct Rennes 5-2; 11 Oct Strasbourg 2-1; 20 Sep Lille 2-1).
- Lens last 5 away: W L W L D (28 Nov Angers 5-2; 30 Oct Lille 0-1; 17 Oct Troyes 3-1; 18 Sep Monaco 1-2; 13 Sep Le Mans 2-2).

**Surprising:**
- Lens: no clean sheet in any of 13 league games (GA 19). Both teams scored in 10 of 13. 9 of 13 over 2.5 goals (3.2 goals per game). Lost 3 of their last 5 league games, the latest 0-1 at home to Le Havre (18th and bottom with 5 pts) on 5 Dec. The CL results (WEB, unverified) include a 1-9 home defeat to Como, which would be a heavy defeat if correct. I could not corroborate that score and it is a single snippet.
- Nice: 16 GF and 9 GA in 7 home games (4W 2D 1L; PSG 3-2 was the one home loss). Away: 5 GF 8 GA, 2W 0D 4L (6 pts in 6). Failed to score in their last league game (0-1 at Marseille); 4 games without scoring in 13.
- Nice have scored 4 or more in 2 of their last 5 (Troyes 4-1, Rennes 5-2).

---

## Game 5: Sunderland v Nottingham Forest (Premier League)
**Kickoff:** Sun 13 Dec 17:00 EAT = 14:00 GMT, Stadium of Light. Matches the card (WEB snippet, "Sunday 13 December, 2pm GMT"; single listing, not opened).

**Weather:** not found.

**H2H (CSV-hist E0, league only; the data starts in 2019-20, so Championship-era meetings are not covered):**

| Date | Venue | Score | Sunderland view |
|---|---|---|---|
| 24 Apr 2026 | Sunderland | Sunderland 0-5 Forest | L |
| 27 Sep 2025 | Forest | Forest 0-1 Sunderland | W |

- Fewer than 5 meetings in the data (2 in the league). Sunderland W1 L1. At Sunderland in the data: 1 (0-5). Older Championship meetings exist before 2019-20; I did not look them up.

**Position (CSV-live E0, 14 played, 24 left):**
- Sunderland 18th, 12 pts, 3W 3D 8L, GF 10 GA 21, GD -11. Level on 12 pts with Ipswich (17th, GD -10). 2 pts below Forest. 1 pt above Man United (19th, 11) and 4 above Crystal Palace (20th, 8).
- Nottingham Forest 15th, 14 pts, 3W 5D 6L, GF 13 GA 18, GD -5. 1 pt behind Coventry (14th, 15). 2 pts above 17th Ipswich and 2 above 18th Sunderland.
- Home-only: Sunderland 6 played, 2W 1D 3L, 7 pts, GF 2 GA 6, ranked 18th. Forest 7 home games, 8 pts, GF 6 GA 6, ranked 15th.
- Away-only: Sunderland 8 played, 5 pts, GF 8 GA 15, ranked 16th. Forest 7 played, 1W 3D 3L, 6 pts, GF 7 GA 12, ranked 14th.

**Form (CSV-live league, plus WEB for European and cup games):**
- Sunderland, last 5 league: 6 Dec Newcastle (A) 1-0 W; 2 Dec Liverpool (A) 1-2 L; 29 Nov Tottenham (H) 0-2 L; 21 Nov Aston Villa (A) 0-0 D; 8 Nov Chelsea (H) 1-0 W.
- **Sunderland are in the Europa League 2026-27 (WEB, 101greatgoals and 11v11 snippets; not confirmed on a UEFA page):** 16 Sep AZ Alkmaar (H) 1-0 W; 15 Oct Torreense (A) 2-1 W; 22 Oct Lech Poznan (A) result not found; 5 Nov Dinamo Zagreb (H) 0-2 L; 26 Nov Jagiellonia (H) 1-1 D (one listing, 11v11); next is Milan (A) on Thu 10 Dec 20:00 (WEB). Carabao Cup: 28 Oct Sunderland 3-2 Brentford (4th round, WEB single snippet); quarter-final v Crystal Palace in the week of 14 Dec.
- Sunderland last 5 in all competitions, using the above (the EL 26 Nov game unconfirmed): 6 Dec W 1-0 (A, league); 2 Dec L 1-2 (A, league); 29 Nov L 0-2 (H, league); 26 Nov D 1-1 (H, Europa League); 21 Nov D 0-0 (A, league).
- Forest, last 5: 5 Dec Brighton (H) 0-0 D; 2 Dec Hull (A) 1-1 D; 27 Nov Chelsea (H) 3-2 W; 21 Nov Bournemouth (A) 0-2 L; 7 Nov Man City (H) 3-1 W. WEB found nothing showing Forest in European competition in 2026-27 (a UEFA page snippet says they are not in the Europa League this season); the Conference League was not checked. No Forest cup game was found, and the Carabao Cup 4th round (27-29 Oct) was before this window.
- Sunderland last 5 at home: L W D L L (29 Nov Tottenham 0-2; 8 Nov Chelsea 1-0; 25 Oct Leeds 0-0; 10 Oct Brighton 0-2; 12 Sep Arsenal 0-2).
- Forest last 5 away: D L L D L (2 Dec Hull 1-1; 21 Nov Bournemouth 0-2; 31 Oct Brentford 0-2; 23 Oct Ipswich 1-1; 11 Oct Crystal Palace 1-3).

**Surprising:**
- Sunderland at home: 2 goals scored in 6 home games, with 4 of 6 without scoring and none of the 6 over 2.5 goals. 3 clean sheets at home. Both teams scored in none of the 6 home games. Overall 6 failed-to-score games in 14.
- Forest: failed to score in 7 of 14. They won 5-0 at the Stadium of Light on 24 Apr 2026; squads between then and now were not compared.
- Sunderland have a Europa League away trip (Milan) on Thu 10 Dec, 3 days before this game (WEB, single snippet).
- Sunderland's 10 goals scored is the lowest in the batch.

---

## Game 6: Lorient v Lille (Ligue 1)
**Kickoff:** Sun 13 Dec 17:00 EAT = 15:00 France. Not checked against a separate fixture list.

**Weather:** not found.

**H2H (CSV-hist F1, league only):**

| Date | Venue | Score | Lorient view |
|---|---|---|---|
| 8 Mar 2026 | Lille | Lille 1-1 Lorient | D |
| 30 Aug 2025 | Lorient | Lorient 1-7 Lille | L |
| 14 Jan 2024 | Lille | Lille 3-0 Lorient | L |
| 27 Aug 2023 | Lorient | Lorient 4-1 Lille | W |
| 2 Apr 2023 | Lille | Lille 3-1 Lorient | L (over 3 years) |

- Lorient W1 D1 L3. At Lorient in these five: L (1-7), W (4-1). Total goals in the 5 meetings: 22 (4.4 per game, skewed by the 1-7 and 4-1). Lorient were in Ligue 2 in 2024-25 (F2_2425).

**Position (CSV-live F1, 13 played, 21 left, 18 teams):**
- Lorient 10th, 19 pts, 5W 4D 4L, GF 12 GA 11, GD +1. 8 pts above 16th Troyes (11). 3 behind 6th Lille.
- Lille 6th, 22 pts, 6W 4D 3L, GF 16 GA 11, GD +5. 2 pts behind 2nd Marseille and 3rd Paris FC (24 each). 10 behind leader PSG (32). 1 above 7th Brest (21).
- Home-only: Lorient 6 played, 2W 2D 2L, 8 pts, GF 6 GA 7, ranked 13th. Lille 7 home games, 12 pts, GF 8 GA 5, ranked 8th.
- Away-only: Lorient 7 played, 11 pts, GF 6 GA 4, ranked 4th. Lille 6 played, 3W 1D 2L, 10 pts, GF 8 GA 6, ranked 6th.

**Form (CSV-live):**
- Lorient, last 5: 5 Dec Strasbourg (A) 2-0 W; 28 Nov Paris SG (A) 0-2 L; 22 Nov Rennes (H) 1-1 D; 8 Nov Le Havre (A) 2-0 W; 2 Nov Brest (H) 0-2 L.
- Lille, last 5: 5 Dec Auxerre (H) 1-1 D; 28 Nov Le Mans (A) 1-2 L; 21 Nov Lyon (H) 0-1 L; 8 Nov Rennes (A) 2-1 W; 30 Oct Lens (H) 1-0 W. Lille's European (2026-27) and Coupe de France status was **not checked**; the league dates show no midweek gap that needs explaining, but that is not proof.
- Lorient last 5 at home: D L W W D (22 Nov Rennes 1-1; 2 Nov Brest 0-2; 18 Oct Monaco 1-0; 10 Oct Paris FC 1-0; 12 Sep Toulouse 2-2).
- Lille last 5 away: L W D L W (28 Nov Le Mans 1-2; 8 Nov Rennes 2-1; 25 Oct Monaco 1-1; 20 Sep Nice 1-2; 3 Sep Toulouse 1-0).

**Surprising:**
- Lorient: 7 clean sheets in 13, the most in this batch. 10 of 13 games under 2.5 goals; goals per game 1.8, the lowest of the 12 teams. 12 GF. Away table 4th (11 pts from 7), home table 13th.
- Lille: 5 clean sheets in 13, 9 of 13 under 2.5 goals (2.1 goals per game). Lille scored in 12 of 13; they have not won in their last 3 (D L L) after wins on 30 Oct and 8 Nov.
- The 1-7 on 30 Aug 2025 sits against low 2026-27 league goal totals for both teams; these are separate data points.

---

## JSON ledger lines (null = not found; captured 2026-12-08)
```
{"n": 1, "profile": {"h2h_home_view": "D W W W D", "h2h_meetings": 5, "home_pos": 16, "away_pos": 6, "teams": 20, "home_form": "D D L D D", "away_form": "D D W W L", "weather": null, "captured": "2026-12-08 EAT"}}
{"n": 2, "profile": {"h2h_home_view": "W D W D L", "h2h_meetings": 5, "home_pos": 15, "away_pos": 18, "teams": 20, "home_form": "W L L D L", "away_form": "L D L L L", "weather": null, "captured": "2026-12-08 EAT"}}
{"n": 3, "profile": {"h2h_home_view": "L D W D D", "h2h_meetings": 5, "home_pos": 5, "away_pos": 4, "teams": 18, "home_form": "W W W L D", "away_form": "W L L W D", "weather": null, "division": "Ligue 2", "captured": "2026-12-08 EAT"}}
{"n": 4, "profile": {"h2h_home_view": "D L W D W", "h2h_meetings": 5, "home_pos": 8, "away_pos": 11, "teams": 18, "home_form": "L W L W W", "away_form": "L W D L L", "weather": null, "captured": "2026-12-08 EAT"}}
{"n": 5, "profile": {"h2h_home_view": "L W", "h2h_meetings": 2, "home_pos": 18, "away_pos": 15, "teams": 20, "home_form": "W L L D W", "away_form": "D D W L W", "weather": null, "captured": "2026-12-08 EAT"}}
{"n": 6, "profile": {"h2h_home_view": "D L L W L", "h2h_meetings": 5, "home_pos": 10, "away_pos": 6, "teams": 18, "home_form": "W L D W L", "away_form": "D L L W W", "weather": null, "captured": "2026-12-08 EAT"}}
```
Form strings are league only, newest first (all-competition strings differ for Lens and Sunderland, see their blocks).

## Not verified or not found
- Weather for all six (APIs blocked, searches returned nothing dated).
- European and cup games in the form windows for Lille, Nice, Lorient, Metz and Reims; Lens CL dates other than 24 Nov; Forest's Conference League status.
- Every WEB item (Carabao Cup scores, Sunderland Europa League results, Lens Champions League results, kickoff times) is a single search snippet, not checked against a results page.
- Competition format (relegation, promotion and play-off rules) for all four divisions.
- Official table tiebreaks for tied clubs (Sassuolo and Udinese; Sunderland and Ipswich on points).
- Squad news and injuries were not part of this task and were not searched.
