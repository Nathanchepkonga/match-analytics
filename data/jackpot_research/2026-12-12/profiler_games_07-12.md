# Profiler: games 7-12, card 2026-12-12 (Sun 13 Dec fixtures)

Captured Tue 8 Dec 2026. DATA ONLY, no picks. Context factors, not predictions (our own tests found form, H2H and tables already priced).

## Source key
- **CSV-live** = /home/user/match-analytics/data/football_data_live/*_2627.csv (league games only, last row 6-7 Dec 2026). I rebuilt tables and form from it. It has NO cup or European games. Tables use points, then goal difference, then goals for. Official tiebreaks may differ.
- **CSV-hist** = /home/user/match-analytics/data/football_data/*_YYYY.csv (2019-20 to 2025-26) and new_NOR.csv (Eliteserien). All H2H scores below come from these, league games only.
- **WS** = WebSearch snippets (AI-summarised, can be wrong). I could not WebFetch any site (hosts blocked) and curl to Open-Meteo/Wikipedia fails, so no page was opened directly.
- WebSearch budget ran out partway. The cup and European checks (Mainz, Freiburg, Athletic, Monaco, Granada, Girona, Deportivo) were NOT done. Nothing on cup or European form is verified.

## Summary table

| # | Match | Competition (confirmed?) | H2H, home view (last 5 in CSV-hist) | Weather | Positions (CSV-live) | Form, league only, newest first (home / away) |
|---|---|---|---|---|---|---|
| 7 | Mainz v Freiburg | Bundesliga, 12 played each (WS says matchday 14 from sources, card not confirmed) | W0 D3 L2 (4 of 5 older than 12 months; all Bundesliga) | not found | Mainz 9th/18, 16 pts. Freiburg 4th/18, 24 pts. Home-only: Mainz 16th (4 pts from 6). Away-only: Freiburg 4th (10 pts from 5) | W W L L L / D D W W W |
| 8 | Granada v Girona | LaLiga Hypermotion (Segunda), Estadio Nuevo Los Carmenes. Not Copa. (WS) | Only 2 meetings in 2019-26 data, both La Liga 2023-24 (Granada 2-4, 0-7). Both older than 2 years, different division. Home view W0 D0 L2 | not found | Granada 3rd/22, 31 pts, 16 played. Girona 4th/22, 30 pts, 17 played. Home-only: Granada 7th. Away-only: Girona 10th | D W D W W / W L W W L |
| 9 | Dep. La Coruna v Athletic | LaLiga EA Sports (Primera), Riazor. Not Copa. (WS) | No league meeting in 2019-26 data (Depor was in Segunda). WS snippet only: 12 meetings, Depor 4 W, 5 D, Athletic 3 W (undated, unverified) | not found | Athletic 8th/20, 20 pts, 14 played. Depor 12th/20, 18 pts, 15 played. Home-only: Depor 15th. Away-only: Athletic 12th | W L L D W / D W L D W |
| 10 | Casa Pia v Nacional | Liga Portugal (Primeira), 13 played each. Venue per WS: Estadio Municipal de Rio Maior | W1 D1 L2 (only 4 meetings in data, 2024-26) | not found | Nacional 13th/18, 13 pts. Casa Pia 15th/18, 10 pts. Home-only: Casa Pia 18th/18 (1 pt from 6). Away-only: Nacional 14th | D D D L W / L W W L W |
| 11 | Lillestrom v Tromso | Eliteserien, round 30 of 30 (final round), Aarasen (WS) | W1 D1 L3 (5 Eliteserien meetings 2023-26) | not found. Pitch: natural grass per SNL (WS), not confirmed for 2026 | After round 29 (WS, unverified): Lillestrom 4th, 51 pts. Tromso 5th, 47 pts. 16 teams | L W W W W / W D W L L (round-29 results from WS only) |
| 12 | Rennes v Monaco | Ligue 1, 13 played each | W1 D0 L4 | not found | Monaco 5th/18, 23 pts. Rennes 9th/18, 20 pts. Home-only: Rennes 2nd (16 pts from 7). Away-only: Monaco 5th (11 pts from 7) | W L D L L / W W D D L |

## Kickoff-time warnings (card times are EAT, UTC+3)
Card kickoffs convert to local time as follows. Several do not match the sources I found.
- Mainz v Freiburg: 17:30 EAT = 15:30 CET. No source found.
- Granada v Girona: 18:15 EAT = 16:15 CET. WS sources conflict (Sofascore 19:00 UTC, Foot Mercato 20:00, Futboltotal 11:00 CET, one site 09:00, Footballticketnet "TBA"). None match the card. Footballticketnet says sold out.
- Deportivo v Athletic: 18:15 EAT = 16:15 CET. WS: Futboltotal 11:00 CET. Gidstats, Starting11 and Sportscafe 16:00 UTC (= 17:00 CET = 19:00 EAT). None match the card.
- Casa Pia v Nacional: 18:30 EAT = 15:30 WET. ESPN calendar shows 15:30 on 13/12, consistent with the card (opponent not visible in the snippet).
- Lillestrom v Tromso: 19:00 EAT = 17:00 CET. One WS source gives 17:00 and another 16:00. The card matches the 17:00 one.
- Rennes v Monaco: 19:15 EAT = 17:15 CET. A German site says SATURDAY 12 Dec 20:00. foot-africa says Sunday 13 Dec 11:15 at Roazhon Park. The card says Sunday 17:15 CET. **Date and time conflict, check the LFP calendar.**

## Per-match blocks

### 7. Mainz v Freiburg (Bundesliga)
- **Competition:** Bundesliga (CSV-live D1, 108 games played, last on 6 Dec 2026). No cup tie found, but cups and Europe were not searched.
- **H2H** (CSV-hist D1, all Bundesliga, home team listed first):
  - 12 Apr 2026, Mainz 0-1 Freiburg
  - 30 Nov 2025, Freiburg 4-0 Mainz
  - 15 Mar 2025, Mainz 2-2 Freiburg
  - 3 Nov 2024, Freiburg 0-0 Mainz
  - 21 Apr 2024, Freiburg 1-1 Mainz
  - Home view: W0 D3 L2.
  - At Mainz (last 4 in data: 2026, 2025, Dec 2023, Mar 2023): L, D, L, D.
  - Everything is within 3 years except the 21 Apr 2024 game (about 2 years 8 months, so also inside).
  - WS background: the 4-0 in Nov 2025 was Mainz's heaviest defeat of that season, and coach Henriksen was sacked days later.
- **Table (CSV-live):**
  - Freiburg 4th: P12, 24 pts, GF24 GA13, GD +11. Mainz 9th: P12, 16 pts, GF24 GA24, GD 0.
  - Leaders: Dortmund 27, Bayern 26, Leverkusen 25.
  - Points at positions 5 / 6 / 7: 22 / 19 / 19. Relegation-playoff position (16th): 7 pts.
  - Mainz is 8 pts behind 4th and 9 pts above 16th. Freiburg is 3 pts behind 1st.
  - 22 league games remain for each.
- **Form, league (CSV-live), newest first:**
  - Mainz: 5 Dec RB Leipzig (A) 1-3 W. 28 Nov Union Berlin (H) 2-1 W. 22 Nov Augsburg (A) 3-1 L. 7 Nov Bayern (H) 1-2 L. 30 Oct Elversberg (A) 4-1 L.
  - Mainz last 5 at home: Union 2-1 W, Bayern 1-2 L, Bremen 2-3 L, Leverkusen 3-4 L, Frankfurt 1-3 L.
  - Freiburg: 5 Dec Hoffenheim (H) 1-1 D. 29 Nov Leipzig (H) 2-2 D. 21 Nov Elversberg (A) 0-1 W. 8 Nov Union (H) 2-0 W. 31 Oct Augsburg (A) 1-2 W.
  - Freiburg last 5 away: Elversberg 0-1 W, Augsburg 1-2 W, Leverkusen 2-1 W, Frankfurt 2-2 D, Paderborn 0-1 W.
  - Gap: Mainz played 7 Nov then 22 Nov (international break).
  - Cup and European games: NOT checked. Mainz's 6 league games in the file run 12 Sep to 5 Dec, so any midweek games are not shown.
- **Weather:** not found (WS only returned December climate averages: highs about 6 C, frequent showers, 80% frozen mix on one undated page). No forecast numbers.

### 8. Granada v Girona (Segunda, not Copa)
- **Competition:** Both clubs are in SP2 in CSV-live (22 teams), so this is Segunda ("LaLiga Hypermotion"). WS (Foot Mercato, Fichajes) calls it matchday 18. Estadio Nuevo Los Carmenes, Sun 13 Dec. No Copa tie found for this date.
- **H2H** (CSV-hist; the data only goes back to 2019-20):
  - 24 May 2024, Girona 7-0 Granada (La Liga)
  - 18 Sep 2023, Granada 2-4 Girona (La Liga)
  - No other meetings 2019-26. Granada was in La Liga 2019-22 and Girona in Segunda, then the reverse in 2022-23. Older meetings and Copa games not checked.
  - Home view: W0 D0 L2. Fewer than 5 meetings found. Both are old (2.5+ years) and from a different division.
- **Table (CSV-live):**
  - Almeria 38 (17 played), Castellon 37 (16), Granada 3rd 31 (P16, GF25 GA16, GD +9), Girona 4th 30 (P17, GF30 GA17, GD +13).
  - Points at 6th / 7th: 29 / 28. Granada is 6 pts behind 2nd (with a game fewer than Girona). Girona is 7 behind 2nd.
  - Points at 18th / 19th: 16 / 15.
  - Which places are promotion or play-off was not verified this session. The usual Segunda format is 2 direct and 4 play-off places, which I did not confirm. Check a dated source.
  - Games left: 42 minus played, so Granada 26, Girona 25.
  - Home-only: Granada 7th (P7, 16 pts, 13-6). Away-only: Girona 10th (P7, 10 pts, 10-9).
- **Form, league (CSV-live), newest first:**
  - Granada: 6 Dec Sp Gijon (A) 0-0 D. 29 Nov Ceuta (H) 3-1 W. 21 Nov Sabadell (A) 1-1 D. 15 Nov Las Palmas (H) 1-0 W. 1 Nov Eldense (A) 0-2 W.
  - Granada last 5 at home: Ceuta 3-1 W, Las Palmas 1-0 W, Valladolid 2-1 W, Cadiz 2-0 W, Andorra 2-3 L.
  - Girona: 6 Dec Valladolid (H) 2-0 W. 28 Nov Eldense (A) 3-2 L. 22 Nov Eibar (H) 2-1 W. 14 Nov Oviedo (A) 1-2 W. 8 Nov Almeria (H) 0-1 L.
  - Girona last 5 away: Eldense 3-2 L, Oviedo 1-2 W, Sociedad B 1-0 L, Tenerife 1-1 D, Cadiz 1-2 W.
  - Copa del Rey: NOT checked.
- **Weather:** not found.

### 9. Deportivo La Coruna v Athletic Bilbao (LaLiga Primera, not Copa)
- **Competition:** Both in SP1 in CSV-live, so this is Primera. WS (Futboltotal, Starting11, Gidstats) lists it as LaLiga EA Sports 2026-27 Jornada 16, Sun 13 Dec, Riazor. No Copa tie found.
- **H2H:** no meeting in CSV-hist 2019-26 (Depor was in Segunda). One WS snippet (Starting11) says 12 meetings, Depor 4 W, 5 D, Athletic 3 W, undated and unverified. The last 5 competitive meetings were not found, and any would be old and from a different era, so rule R4 applies.
- **Table (CSV-live, 20 teams):**
  - Barcelona 45, Real Madrid 37, Atletico 34, Betis 30 (4th).
  - Athletic 8th: P14, 20 pts, GF20 GA16, GD +4. Deportivo 12th: P15, 18 pts, GF19 GA23, GD -4.
  - Points at 5th / 6th / 7th: 25 / 22 / 21. Points at 17th / 18th: 13 / 12.
  - Athletic is 1 pt behind 7th and 10 behind 4th. Depor is 3 behind 7th and 5 above 17th.
  - Athletic has one game in hand on Depor (14 v 15 played). Reason not checked (a cup or European game is possible, unverified).
  - Home-only: Depor 15th (P7, 9 pts, 9-11). Away-only: Athletic 12th (P6, 8 pts, 8-9).
- **Form, league (CSV-live), newest first:**
  - Depor: 5 Dec Santander (A) 1-2 W. 29 Nov Barcelona (H) 1-5 L. 21 Nov Alaves (A) 3-1 L. 7 Nov Espanol (A) 0-0 D. 2 Nov Osasuna (H) 2-1 W.
  - Depor last 5 at home: Barcelona 1-5 L, Osasuna 2-1 W, Levante 1-1 D, Betis 1-1 D, Sevilla 0-1 L.
  - Athletic: 6 Dec Real Madrid (H) 1-1 D. 28 Nov Malaga (A) 3-4 W. 20 Nov Espanol (H) 0-1 L. 7 Nov Osasuna (A) 1-1 D. 1 Nov Real Sociedad (H) 2-1 W.
  - Athletic last 5 away: Malaga 3-4 W, Osasuna 1-1 D, Levante 3-1 W, Valencia 0-0 D, Celta 0-2 W.
  - Cup and European games: NOT checked for either club.
- **Weather:** not found (A Coruna searches returned no forecast for the date). Coastal city, so wind/rain are not ruled out, but no data.

### 10. Casa Pia v Nacional (Liga Portugal)
- **Competition:** Liga Portugal (Primeira), 18 teams, CSV-live P1. WS (Sport Flash, ESPN): Sun 13 Dec. Sport Flash lists the venue as Estadio Municipal de Rio Maior. The ground was not verified further. ESPN calendar shows 15:30 local.
- **H2H** (CSV-hist P1, all Primeira; home team listed first):
  - 8 Feb 2026, Nacional 0-0 Casa Pia
  - 30 Aug 2025, Casa Pia 0-2 Nacional
  - 16 Mar 2025, Nacional 3-1 Casa Pia
  - 25 Oct 2024, Casa Pia 1-0 Nacional
  - Only 4 meetings in the data. Home view: W1 D1 L2. Casa Pia at home: W1 L1.
- **Table (CSV-live):**
  - Porto 37, Benfica 34, Sporting 27, Santa Clara 25 (4th).
  - Nacional 13th: P13, 13 pts, GF13 GA24, GD -11. Casa Pia 15th: P13, 10 pts, GF9 GA23, GD -14.
  - Points at 15th / 16th / 17th: 10 / 9 / 8. Casa Pia is 1 pt above 16th and 2 above 17th (position-to-relegation mapping unverified).
  - Games left: 21 each.
  - Home-only: Casa Pia 18th of 18 (P6, 1 pt, GF2 GA16). Away-only: Nacional 14th (P6, 4 pts, 6-10).
  - Casa Pia's league goals so far: 9 in 13 games.
- **Form, league (CSV-live), newest first:**
  - Casa Pia: 6 Dec Rio Ave (A) 2-2 D. 30 Nov Braga (H) 1-1 D. 7 Nov Alverca (A) 1-1 D. 30 Oct Sporting (H) 0-2 L. 24 Oct Estrela (A) 0-2 W.
  - Casa Pia last 5 at home: Braga 1-1 D, Sporting 0-2 L, Santa Clara 0-1 L, Porto 1-4 L, Moreirense 0-1 L.
  - Nacional: 5 Dec Benfica (H) 0-4 L. 27 Nov Maritimo (A) 1-2 W. 8 Nov Academico Viseu (H) 1-0 W. 1 Nov Arouca (A) 1-0 L. 25 Oct Braga (H) 1-0 W.
  - Nacional last 5 away: Maritimo 1-2 W, Arouca 1-0 L, Rio Ave 3-2 L, Sporting 2-0 W, Guimaraes 1-0 W.
  - Gaps over 2 weeks: both had one between 7-8 Nov and 27-30 Nov (international break). Taca de Portugal and Taca da Liga not checked.
- **Weather:** not found.

### 11. Lillestrom v Tromso (Eliteserien, not a play-off or cup)
- **Competition:** Eliteserien 2026, round 30 of 30, per Sportradar "Matchday 30" listing, ESPN and a Sofascore snippet (WS). Aarasen stadium, Lillestrom, Sun 13 Dec. This looks like the final league round, not a cup or play-off. The final-table consequences (which places give European football, any play-off) were NOT verified. Check a dated source (fotball.no, NRK).
- **H2H** (CSV-hist new_NOR.csv, all Eliteserien, home team listed first). No 2025 meetings, Lillestrom was not in the top flight.
  - 15 Apr 2026, Tromso 0-0 Lillestrom
  - 25 Aug 2024, Lillestrom 0-1 Tromso
  - 2 Jun 2024, Tromso 1-2 Lillestrom
  - 6 Aug 2023, Tromso 3-1 Lillestrom
  - 2 Jul 2023, Lillestrom 0-1 Tromso
  - Home (Lillestrom) view: W1 D1 L3. At Aarasen over the last 4 in data (2024, 2023, Aug 2022, Sep 2021): L, L, D, W.
  - WS snippet: all-time record Lillestrom 17 W, Tromso 10 W, 6 D (FotMob, undated).
- **Table:**
  - CSV-live-equivalent, new_NOR.csv through 30 Nov (28 played each): 1 Bodo/Glimt 68, 2 Viking 65, 3 Lillestrom 51 (GD +8), 4 Rosenborg 50, 5 Molde 44, 6 Tromso 44 (GD +4), 7 Brann 39.
  - Round 29 per WS (unverified AI summary, partly conflicting): Kristiansund 4-0 Lillestrom (6 Dec), Tromso 5-0 Start (6 Dec), Molde 3-5 Viking (4 Dec), Aalesund 1-4 Bodo/Glimt, HamKam 3-3 Sandefjord.
  - The same source gives, after round 29: Bodo/Glimt 71, Viking 68, Lillestrom 4th on 51 pts (16 W 3 D 10 L, 43-39), Tromso 5th on 47 pts (13 W 8 D 8 L, 53-44). These agree with my CSV arithmetic, so the table is plausible, but the 6 Dec scores are not confirmed.
  - One Statshub snippet labelled a Lillestrom fixture "Matchday 30" on 6 Dec. That conflicts with the 13 Dec round-30 reading. Unresolved.
  - Home-only and away-only tables: not computed for round 29. Not found.
- **Form, league, newest first (CSV through 30 Nov, then WS for 6 Dec):**
  - Lillestrom: 6 Dec Kristiansund (A) 4-0 L (WS only). 30 Nov HamKam (H) 2-0 W. 22 Nov Sarpsborg (A) 0-2 W. 8 Nov Aalesund (H) 3-2 W. 1 Nov Start (A) 0-1 W.
  - Tromso: 6 Dec Start (H) 5-0 W (WS only). 29 Nov Sandefjord (A) 2-2 D. 21 Nov Viking (H) 3-2 W. 8 Nov Bodo/Glimt (H) 0-2 L. 1 Nov Valerenga (A) 4-0 L.
  - Home-only form for Lillestrom and away-only for Tromso: not compiled. Norwegian Cup and European games not checked. Both clubs' cup results (the Norwegian Cup final is usually November) not verified.
- **Pitch and weather:**
  - Aarasen: natural grass according to SNL (snl.no) and a Dagbladet piece (WS), "not confirmed for the current season". Heating or covers not found. Lillestrom's indoor artificial hall (LSK-hallen at Kjeller) is a separate venue.
  - No forecast found for 13 Dec. yr.no pages came back undated. Windfinder showed about 2 C overnight on an unclear date. Not usable.
  - I did not verify whether Tromso's own ground is artificial. It is irrelevant here as the game is at Lillestrom.

### 12. Rennes v Monaco (Ligue 1)
- **Competition:** Ligue 1, 18 teams, 13 played each (CSV-live F1). WS says matchday 14. Date and time conflict, see the warning above (Sat 12 Dec 20:00 vs Sun 13 Dec).
- **H2H** (CSV-hist F1, all Ligue 1, home team listed first):
  - 31 Jan 2026, Monaco 4-0 Rennes
  - 22 Nov 2025, Rennes 4-1 Monaco
  - 25 Jan 2025, Monaco 3-2 Rennes
  - 5 Oct 2024, Rennes 1-2 Monaco
  - 7 Apr 2024, Monaco 1-0 Rennes
  - Home (Rennes) view: W1 D0 L4. At Rennes in the last 4 in data (Nov 2025, Oct 2024, Dec 2023, May 2023): W, L, L, W.
- **Table (CSV-live):**
  - PSG 32, Marseille 24, Paris FC 24, Lyon 23. Monaco 5th: P13, 23 pts, GF19 GA14, GD +5. Rennes 9th: P13, 20 pts, GF28 GA28, GD 0.
  - Points at 4th / 5th / 6th: 23 / 23 / 22. Points at 15th / 16th / 17th: 12 / 11 / 8.
  - Monaco is level on points with 4th (on goal difference or goals, 5th). Rennes is 3 pts behind 5th and 8 above 16th.
  - Games left: 21 each.
  - Home-only: Rennes 2nd (P7, 16 pts, 18-10). Away-only: Monaco 5th (P7, 11 pts, 9-8).
- **Form, league (CSV-live), newest first:**
  - Rennes: 6 Dec Brest (H) 4-3 W. 29 Nov Toulouse (A) 3-2 L. 22 Nov Lorient (A) 1-1 D. 8 Nov Lille (H) 1-2 L. 30 Oct Nice (A) 5-2 L.
  - Rennes last 5 at home: Brest 4-3 W, Lille 1-2 L, Strasbourg 3-0 W, Auxerre 4-1 W, Marseille 1-0 W.
  - Monaco: 5 Dec Angers (H) 2-1 W. 29 Nov Lyon (A) 1-3 W. 21 Nov Auxerre (H) 1-1 D. 8 Nov Le Mans (A) 1-1 D. 1 Nov Paris FC (A) 3-1 L.
  - Monaco last 5 away: Lyon 1-3 W, Le Mans 1-1 D, Paris FC 3-1 L, Lorient 1-0 W, Strasbourg 1-1 D.
  - Coupe de France and European games: NOT checked (Monaco midweek European fixtures possible, unverified).
- **Weather:** not found.

## Things worth noting
- Competitions are confirmed from CSV-live membership plus WS: 8 is Segunda (both clubs in SP2), 9 is Primera, 11 is the Eliteserien final round. No Copa del Rey tie was found for 13 Dec in either Spanish game.
- Mainz are 16th of 18 in home-only points, and Freiburg 4th in away-only points (small samples of 5-6 games).
- Casa Pia have 1 point and 2 goals from 6 home league games (GA 16). WS lists their venue as Rio Maior (unverified).
- Granada have played one game fewer than Girona, Athletic one fewer than Depor, and the cause is unchecked.
- Kickoff times and the date of game 12 conflict between sources and the card (see warnings).
- The Lillestrom and Tromso round-29 results rest on WS summaries only.

## Not found / not done
- Weather forecast for all six venues (APIs blocked, WebSearch returned only climate averages or undated pages). No temperature, rain or wind numbers are claimed.
- Cup and European results for Mainz, Freiburg, Athletic, Monaco, Granada, Girona, Deportivo, Casa Pia, Nacional, Rennes, Lillestrom and Tromso.
- Dep. La Coruna v Athletic H2H last 5 (not in repo data).
- Verified European, promotion and relegation place mappings for each table (listed as points at positions only).
- Eliteserien round-29 results from a direct results page, and Eliteserien home/away tables.

## Ledger JSON
{"n": 7, "profile": {"h2h_home_view": "L L D D D", "h2h_meetings": 5, "home_pos": 9, "away_pos": 4, "teams": 18, "home_form": "W W L L L", "away_form": "D D W W W", "weather": {"temp_c": null, "rain_mm": null, "rain_pct": null, "wind_kmh": null, "gust_kmh": null, "flag": null}, "captured": "2026-12-08 EAT"}}
{"n": 8, "profile": {"h2h_home_view": "L L", "h2h_meetings": 2, "home_pos": 3, "away_pos": 4, "teams": 22, "home_form": "D W D W W", "away_form": "W L W W L", "weather": {"temp_c": null, "rain_mm": null, "rain_pct": null, "wind_kmh": null, "gust_kmh": null, "flag": null}, "captured": "2026-12-08 EAT"}}
{"n": 9, "profile": {"h2h_home_view": null, "h2h_meetings": null, "home_pos": 12, "away_pos": 8, "teams": 20, "home_form": "W L L D W", "away_form": "D W L D W", "weather": {"temp_c": null, "rain_mm": null, "rain_pct": null, "wind_kmh": null, "gust_kmh": null, "flag": null}, "captured": "2026-12-08 EAT"}}
{"n": 10, "profile": {"h2h_home_view": "D L W L", "h2h_meetings": 4, "home_pos": 15, "away_pos": 13, "teams": 18, "home_form": "D D D L W", "away_form": "L W W L W", "weather": {"temp_c": null, "rain_mm": null, "rain_pct": null, "wind_kmh": null, "gust_kmh": null, "flag": null}, "captured": "2026-12-08 EAT"}}
{"n": 11, "profile": {"h2h_home_view": "D L W L L", "h2h_meetings": 5, "home_pos": 4, "away_pos": 5, "teams": 16, "home_form": "L W W W W", "away_form": "W D W L L", "weather": {"temp_c": null, "rain_mm": null, "rain_pct": null, "wind_kmh": null, "gust_kmh": null, "flag": null}, "captured": "2026-12-08 EAT"}}
{"n": 12, "profile": {"h2h_home_view": "L W L L L", "h2h_meetings": 5, "home_pos": 9, "away_pos": 5, "teams": 18, "home_form": "W L D L L", "away_form": "W W D D L", "weather": {"temp_c": null, "rain_mm": null, "rain_pct": null, "wind_kmh": null, "gust_kmh": null, "flag": null}, "captured": "2026-12-08 EAT"}}
