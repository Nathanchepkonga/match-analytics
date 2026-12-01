# Profiler: games 6-9, SportPesa midweek jackpot, Tue 1 Dec 2026
Captured: 2026-12-01 (EAT). Data only, no picks. Card: data/jackpot_ledger/2026-12-01.json.

## Source limits (read first)
- Only the web search tool and the repo's local CSVs were reachable. Open-Meteo, Sky Sports, ESPN, BBC and football-data.co.uk all failed with DNS or proxy errors (not on the session network allow-list). Two things follow:
  - Weather: NOT OBTAINED for any of the four grounds. No forecast could be fetched, and a web search returned only 2025 Met Office articles. Pitch condition and surface: NOT VERIFIED.
  - Fixture or kickoff confirmation and team news: no dated source found.
- Tables, form and head-to-head below come from the repo's own copies of football-data.co.uk results:
  - data/football_data_live/E3_2627.csv (League Two, last result 28/11/2026)
  - data/football_data_live/E0_2627.csv (Premier League, last result 29/11/2026)
  - data/football_data/*.csv (2019-20 to 2025-26 seasons)
  - Tables are recomputed by me from results (points, then goal difference, then goals for). Official tiebreaks may differ.
- The form lists are LEAGUE ONLY. The CSVs hold no cup games (FA Cup, EFL Trophy, Carabao), so any cup tie is missing. Where the gap between games is 14 days or more it is flagged below. The cause (cup, break or postponement) is unverified.
- Cross-check: Sports Mole and matchcalendar League Two snippets (search results, undated and possibly stale) give Crewe 10th/24, Accrington 14th/21, Fleetwood 15th/21, Northampton 17th/19, Bristol Rovers 18th/19. These match my recomputation exactly. Oldham was not in the snippets.

## Competition
- Games 6-8: EFL League Two 2026-27. A ticketing page and a Sky Germany listing in search results name "EFL League Two" for Accrington v Crewe, Tue 1 Dec 2026, 19:45 UK. I found no separate source for Northampton v Fleetwood or Oldham v Bristol Rovers. All four clubs are in the E3 2026-27 file.
- Game 9: Coventry and Ipswich are both in the 2026-27 PREMIER LEAGUE file (E0_2627.csv), so this is a Premier League game, not the Championship. Search could not confirm the fixture (it only returned 2023-26 Championship meetings). The fixture date and 23:00 EAT kickoff rest on the card alone.
- Format caveat: I did not fetch a dated source for promotion, play-off or relegation rules.
  - League Two: assumed 3 up, play-offs 4th to 7th, 2 down.
  - Premier League: assumed 3 down.
  - Please verify before using any "stakes" reading.

## Summary table
| # | Match | H2H (home view, last 5 in local data) | Weather | Positions (pos, P, Pts, GD) | Form, league only, newest first |
|---|---|---|---|---|---|
| 6 | Accrington v Crewe | W2 D1 L2 (5 meetings; at Accrington in those 5: W1 D1 L1) | not obtained | Acc 14th, 17, 21, +4 / Crewe 10th, 17, 24, -1 | Acc D D L D W / Crewe L D D D L |
| 7 | Northampton v Fleetwood | W2 D1 L1 (only 4 meetings found; none since Apr 2024) | not obtained | Nor 17th, 17, 19, -3 / Fle 15th, 17, 21, 0 | Nor L D W D L / Fle D L W W L |
| 8 | Oldham v Bristol Rovers | W2 D1 L1 (only 4 meetings found) | not obtained | Old 23rd, 17, 16, -10 / BRFC 18th, 17, 19, -7 | Old L D L W L / BRFC L W L L D |
| 9 | Coventry v Ipswich | W1 D0 L4 (last 5 meetings; Ipswich won the last 4) | not obtained | Cov 16th, 12, 12, -11 / Ips 15th, 12, 12, -7 | Cov L W L W L / Ips D L L D D |

## Game 6: Accrington v Crewe (EFL League Two)
**Venue and pitch.** Accrington's ground (Wham Stadium; a ticketing page calls it "Crown Ground"). Surface: not verified. Weather: not obtained. Kickoff 19:45 UK local.

**H2H** (football-data CSVs, newest first; scores are home-away):
| Date | Venue | Comp | Score |
|---|---|---|---|
| 2026-04-03 | Accrington | League Two | Accrington 2-0 Crewe |
| 2025-08-09 | Crewe | League Two | Crewe 2-0 Accrington |
| 2025-01-25 | Crewe | League Two | Crewe 0-1 Accrington |
| 2024-09-14 | Accrington | League Two | Accrington 0-1 Crewe |
| 2024-04-06 | Accrington | League Two | Accrington 0-0 Crewe |

- Home view: W2 D1 L2. At Accrington in these 5: W1 D1 L1 (3 games).
- All five are in the same division and within about 3 years. The next older meetings are League One (2021-22) and League Two Dec 2023 (Crewe 3-3 Accrington).
- CONFLICT: one search-result summary (Sky Sports listing, undated) said Crewe won 1-0 at Accrington in April 2026. The CSV says Accrington 2-0 on 2026-04-03. I trust the CSV (results file) but did not see a second results page.

**Table (League Two, 24 teams, 17 played, 29 left each)**
| | Pos | P | W-D-L | GF-GA | GD | Pts | Home table | Away table |
|---|---|---|---|---|---|---|---|---|
| Accrington | 14 | 17 | 4-9-4 | 27-23 | +4 | 21 | 13th (14 pts) | 13th (7 pts) |
| Crewe | 10 | 17 | 5-9-3 | 24-25 | -1 | 24 | 15th (14 pts) | 8th (10 pts) |

- Gaps: 3rd place has 28 pts, 7th (York) has 24 pts, 22nd (Rotherham, 16 played) has 16 pts, 23rd (Oldham) has 16 pts.
- Accrington is 7 behind 3rd, 3 behind 7th and 5 above the bottom two.
- Crewe is 4 behind 3rd, level on points with 7th (behind York on goal difference) and 8 above the bottom two.

**Form** (league only, newest first):
- Accrington (D D L D W):
  - 28/11 away Fleetwood 1-1 D
  - 21/11 home Salford 1-1 D
  - 14/11 away Port Vale 2-4 L
  - 31/10 home Northampton 1-1 D
  - 24/10 away Rochdale 5-0 W
  - Gap: 31/10 to 14/11 is 14 days (cause not verified).
  - Last 5 home league games: 0-0 Newport, 2-0 Cheltenham, 3-1 Gillingham, 1-1 Northampton, 1-1 Salford (W2 D3), all 2026-09-19 to 11-21.
- Crewe (L D D D L):
  - 28/11 home Grimsby 2-3 L
  - 21/11 away Gillingham 3-3 D
  - 14/11 home Newport 2-2 D
  - 31/10 home Barnet 1-1 D
  - 24/10 away Chesterfield 1-5 L
  - Gap: 31/10 to 14/11 is 14 days.
  - Last 5 away league games: 1-1 at Rotherham, 1-0 at Swindon, 0-2 at Exeter, 1-5 at Chesterfield, 3-3 at Gillingham (W1 D2 L2).

**Notable**
- Both sides have 9 draws from 17 league games. Their last meeting at Accrington (3 Apr 2026) was 2-0 to Accrington.
- Crewe's away table (8th) is better than their home table (15th).
- Accrington have drawn 3 of their last 5 league games and are unbeaten in their last 5 home league games (W2 D3).

## Game 7: Northampton v Fleetwood Town (EFL League Two)
**Venue and pitch.** Sixfields (my knowledge, not verified this session). Surface and weather: not obtained.

**H2H** (football-data CSVs; only 4 meetings in the 2019-20 onward data; none in the last 2.5 years, and all in League One):
| Date | Venue | Comp | Score |
|---|---|---|---|
| 2024-04-13 | Fleetwood | League One | Fleetwood 2-0 Northampton |
| 2023-12-09 | Northampton | League One | Northampton 3-0 Fleetwood |
| 2021-01-26 | Fleetwood | League One | Fleetwood 0-0 Northampton |
| 2020-12-01 | Northampton | League One | Northampton 1-0 Fleetwood |

- Home view: W2 D1 L1. At Northampton: W2 (3-0 in Dec 2023, 1-0 in Dec 2020). The most recent meeting is the only one inside 3 years.
- Meetings were in League One, a different division from now (rule R4). Pre-2019 meetings were not checked.

**Table**
| | Pos | P | W-D-L | GF-GA | GD | Pts | Home table | Away table |
|---|---|---|---|---|---|---|---|---|
| Northampton | 17 | 17 | 4-7-6 | 14-17 | -3 | 19 | 22nd (11 pts) | 10th (8 pts) |
| Fleetwood | 15 | 17 | 5-6-6 | 21-21 | 0 | 21 | 7th (16 pts) | 18th (5 pts) |

- Northampton is 9 behind 3rd, 5 behind 7th and 3 above 22nd/23rd (Oldham and Rotherham have 16).
- Fleetwood is 7 behind 3rd, 3 behind 7th and 5 above the bottom two.

**Form** (league only, newest first):
- Northampton (L D W D L):
  - 28/11 away Walsall 0-3 L
  - 24/11 away Port Vale 1-1 D
  - 21/11 home Rochdale 3-2 W
  - 14/11 away Salford 1-1 D
  - 03/11 home Oldham 0-1 L
  - Last 5 home league games: 0-1 Rotherham, 0-1 Tranmere, 2-0 Colchester, 0-1 Oldham, 3-2 Rochdale (W2 L3).
- Fleetwood (D L W W L):
  - 28/11 home Accrington 1-1 D
  - 21/11 away Crawley 1-2 L
  - 14/11 home Tranmere 1-0 W
  - 31/10 home Bristol Rovers 3-1 W
  - 24/10 away Exeter 1-2 L
  - Gap: 31/10 to 14/11 is 14 days.
  - Last 5 away league games: 1-3 at Barnet, 0-1 at Salford, 2-4 at Cheltenham, 1-2 at Exeter, 1-2 at Crawley (W0 D0 L5).

**Notable**
- Large home/away split: Fleetwood are 7th in the home table but 18th away (0 wins in their last 5 away league games). Northampton are 22nd at home but 10th away.
- Northampton's 14 goals scored in 17 games is the lowest in my recomputed table except Exeter's 13.
- Northampton played a 0-1 home loss to Oldham on 03/11 (Oldham's only away win in the last 5).

## Game 8: Oldham v Bristol Rovers (EFL League Two)
**Venue and pitch.** Boundary Park. Surface and weather: not obtained.

**H2H** (football-data CSVs; only 4 meetings found, Oldham were outside the league 2022-25 per my knowledge, not verified):
| Date | Venue | Comp | Score |
|---|---|---|---|
| 2026-02-17 | Oldham | League Two | Oldham 2-0 Bristol Rovers |
| 2025-08-19 | Bristol Rovers | League Two | Bristol Rovers 0-0 Oldham |
| 2022-02-08 | Oldham | League Two | Oldham 2-1 Bristol Rovers |
| 2021-08-17 | Bristol Rovers | League Two | Bristol Rovers 1-0 Oldham |

- Home view: W2 D1 L1. At Boundary Park: W2.
- Two meetings are older than 3 years (rule R4).
- A search snippet (Bristol World, undated) gives an all-time record of 26 Bristol Rovers wins in 61 meetings; not verified.

**Table**
| | Pos | P | W-D-L | GF-GA | GD | Pts | Home table | Away table |
|---|---|---|---|---|---|---|---|---|
| Oldham | 23 | 17 | 4-4-9 | 17-27 | -10 | 16 | 20th (11 pts) | 21st (5 pts) |
| Bristol Rovers | 18 | 17 | 6-1-10 | 21-28 | -7 | 19 | 17th (13 pts) | 14th (6 pts) |

- Oldham are in the bottom two (23rd). They are level on points with 22nd Rotherham (16 played) and 2 above 24th Crawley (14 pts, 15 played, 2 games in hand). They are 12 behind 3rd and 8 behind 7th.
- Bristol Rovers are 3 above the drop zone, 9 behind 3rd and 5 behind 7th.

**Form** (league only, newest first):
- Oldham (L D L W L):
  - 28/11 away Rotherham 0-5 L
  - 21/11 home Exeter 1-1 D
  - 14/11 away Shrewsbury 1-2 L
  - 03/11 away Northampton 1-0 W
  - 31/10 home Crawley 0-1 L
  - Last 5 home league games: 1-4 Salford, 0-0 Accrington, 4-1 Cheltenham, 0-1 Crawley, 1-1 Exeter (W1 D2 L2).
- Bristol Rovers (L W L L D):
  - 28/11 home Tranmere 1-3 L
  - 21/11 away Cheltenham 3-0 W
  - 14/11 home Chesterfield 0-2 L
  - 31/10 away Fleetwood 1-3 L
  - 24/10 home Swindon 0-0 D
  - Gap: 31/10 to 14/11 is 14 days.
  - Last 5 away league games: 0-3 at Gillingham, 1-3 at Crewe, 0-1 at Shrewsbury, 1-3 at Fleetwood, 3-0 at Cheltenham (W1 L4).

**Notable**
- Relegation-zone game: bottom-two side at home against a side 3 points above the line.
- Oldham conceded 5 at Rotherham on 28/11. Bristol Rovers have 10 league defeats from 17.
- Oldham's home league record is 11 pts from 8 games; Bristol Rovers' away record is 6 pts from 8.

## Game 9: Coventry v Ipswich (Premier League 2026-27, per E0 file)
**Venue and pitch.** Coventry Building Society Arena (named in the search results for earlier meetings). Surface and weather: not obtained. Kickoff 23:00 EAT = 20:00 UK per the card.

**H2H** (football-data CSVs, newest first):
| Date | Venue | Comp | Score |
|---|---|---|---|
| 2025-12-29 | Coventry | Championship | Coventry 0-2 Ipswich |
| 2025-12-06 | Ipswich | Championship | Ipswich 3-0 Coventry |
| 2024-04-30 | Coventry | Championship | Coventry 1-2 Ipswich |
| 2023-12-02 | Ipswich | Championship | Ipswich 2-1 Coventry |
| 2020-03-07 | Ipswich | League One | Ipswich 0-1 Coventry |

- Home view: W1 D0 L4. Ipswich have won the last 4 meetings.
- At Coventry (last 3 in data): D (1-1, Dec 2019), L (1-2, Apr 2024), L (0-2, Dec 2025).
- All meetings since 2020 were in the Championship; none in the Premier League. The 2020 match is over 3 years old and in a different division (R4).
- The Dec 2025 scores match the search-result snippets (3-0 and 0-2), which agree with the CSV.

**Table (Premier League, 20 teams, 12 played, 26 left each)**
| | Pos | P | W-D-L | GF-GA | GD | Pts | Home table | Away table |
|---|---|---|---|---|---|---|---|---|
| Coventry | 16 | 12 | 4-0-8 | 13-24 | -11 | 12 | 11th (9 pts) | 19th (3 pts) |
| Ipswich | 15 | 12 | 3-3-6 | 17-24 | -7 | 12 | 13th (8 pts) | 16th (4 pts) |

- Both are on 12 points. They are 1 above 17th Fulham (11) and 3 above 18th (Sunderland, 9).
- Ipswich are 15th on goal difference over Coventry (16th).

**Form** (league only, newest first):
- Coventry (L W L W L):
  - 28/11 away Leeds 0-3 L
  - 21/11 home Crystal Palace 3-2 W
  - 06/11 away Everton 1-3 L
  - 31/10 home Sunderland 3-1 W
  - 24/10 home Fulham 0-1 L
  - Gap: 21/11 to 06/11 is 15 days (cause not verified).
  - Last 5 home league games: 0-5 Brighton, 4-1 Newcastle, 0-1 Fulham, 3-1 Sunderland, 3-2 Crystal Palace (W3 L2).
- Ipswich (D L L D D):
  - 28/11 home Aston Villa 2-2 D
  - 21/11 away Tottenham 0-2 L
  - 08/11 home Bournemouth 1-2 L
  - 31/10 away Hull 2-2 D
  - 23/10 home Nottingham Forest 1-1 D
  - Last 5 away league games: 3-2 at Crystal Palace, 0-1 at Everton, 2-3 at Man City, 2-2 at Hull, 0-2 at Tottenham (W1 D1 L3).

**Notable**
- Coventry have no league draws in 12 games (4W 8L). Ipswich have not won in their last 6 league games (last win 2-1 v Fulham, 10 Oct).
- Coventry's away table is 19th (3 pts); at home they have 9 pts from 6.
- Ipswich have won all 4 of the last 4 meetings, all in the Championship. None of those games was a top-flight meeting.

## Not verified
- All weather forecasts, pitch and surface conditions, and indoor or covered status (all 4 games).
- Kickoff and fixture confirmation for games 7, 8 and 9 (card only); no team news or suspensions found.
- Cup games in each team's recent schedule (CSV is league only).
- Promotion, play-off and relegation rules for 2026-27.
- The April 2026 Accrington v Crewe score, where a search snippet conflicts with the CSV.

## Ledger lines
{"n": 6, "profile": {"h2h_home_view": "W L W L D", "h2h_meetings": 5, "home_pos": 14, "away_pos": 10, "teams": 24, "home_form": "D D L D W", "away_form": "L D D D L", "weather": null, "captured": "2026-12-01 EAT"}}
{"n": 7, "profile": {"h2h_home_view": "L W D W", "h2h_meetings": 4, "home_pos": 17, "away_pos": 15, "teams": 24, "home_form": "L D W D L", "away_form": "D L W W L", "weather": null, "captured": "2026-12-01 EAT"}}
{"n": 8, "profile": {"h2h_home_view": "W D W L", "h2h_meetings": 4, "home_pos": 23, "away_pos": 18, "teams": 24, "home_form": "L D L W L", "away_form": "L W L L D", "weather": null, "captured": "2026-12-01 EAT"}}
{"n": 9, "profile": {"h2h_home_view": "L L L L W", "h2h_meetings": 5, "home_pos": 16, "away_pos": 15, "teams": 20, "home_form": "L W L W L", "away_form": "D L L D D", "weather": null, "captured": "2026-12-01 EAT"}}
