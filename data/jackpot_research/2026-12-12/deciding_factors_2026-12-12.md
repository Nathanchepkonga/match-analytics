# Deciding factors: 17-game card, Sat 12 to Sun 13 Dec 2026

Researched Tue 8 Dec 2026. No slips: the user asked for the factors only.

**Sources**
- Five research agents, in `factors_games_*.md` in this folder.
- Earlier researcher and profiler notes, also in this folder.
- Season numbers from the repo's football-data files (results to 6–7 Dec; Belgium to 29 Nov), in `season_stats_2026-12-12.json`.
- The shot test in `src/shot_signals.py`.

**How to read this sheet**
- **Chances** are the card prices with the bookmaker margin removed, shown as home / draw / away.
- **Arrows:**
  - **→1, →X, →2** mean the fact points to a home win, a draw or an away win.
  - **→goals** and **→few** mean it points to a high-scoring or a low-scoring game.
- **New since the card** marks news from after the card was set (about 7–8 Dec), which the card price may not include. Everything else was public before the card was set.

## Three things that apply to the whole card

1. **Ten teams play in Europe this week, on Tuesday to Thursday.** Their results and injuries come after the card was set.
   - Two Thursday games each involve two teams from this card:
     - Milan v Sunderland feeds games 5 and 17.
     - Freiburg v Panathinaikos feeds games 7 and 14.

   | Team | European game | Days before the card game | Card game |
   |---|---|---|---|
   | Napoli | Tue 8, home v Club Brugge (Champions League) | 5 | 17 |
   | Lens | Wed 9, home v Bodø/Glimt (Champions League) | 3, then the trip to Nice | 4 |
   | Lille | Wed 9, away at Stuttgart (Champions League) | 4 | 6 |
   | Milan | Thu 10, home v Sunderland (Europa League) | 3 | 17 |
   | Sunderland | Thu 10, away at Milan (Europa League) | 3, after flying back | 5 |
   | Rennes | Thu 10, home v Dinamo Zagreb (Europa League) | 3 | 12 |
   | Monaco | Thu 10, away at Brighton (Conference League) | 3, after flying back | 12 |
   | Freiburg | Thu 10, home v Panathinaikos (Conference League) | 3 | 7 |
   | Panathinaikos | Thu 10, away at Freiburg (Conference League) | 3, then the flight to Thessaloniki | 14 |
   | Gent | Thu 10, away at Thun (Conference League) | 3, after flying back | 16 |

2. **Shot numbers are already in the price for games like these.** The test used 49,641 league matches from 2019 to 2026 with closing prices.
   - **Measure:** each team's season-to-date share of the shots on target in its games.
   - **All games:** this share added a tiny amount beyond the price (z 5.1, held-out gain 3.4 × 10⁻⁴).
   - **Balanced games** (favourite at 47% or less, where every game on this card sits): it added nothing (z 0.5, gain negative).
   - **Luck measure:** goals scored and kept out per shot on target, a sign of a team running hot or cold. It added nothing anywhere.
   - **How to use it:** when a team's results and shot numbers disagree (Napoli, Granada, Brentford), the card price is following the shots, and that is not a mistake to exploit.
3. **Earlier tests in this repo point the same way.** Stakes, rest, congestion, mood and losing runs did not beat the closing price over 44,775 matches. So most of the facts below explain the price rather than beat it. What can still move a game is late news: the European games' injuries and rotation, the Thursday and Friday press conferences, Allegri's job, and kick-off and date changes.

## Summary

| # | Match | Chances 1 / X / 2 | Card favourite | Facts add up to | Main thing to check before kick-off |
|---|---|---|---|---|---|
| 1 | Fulham v Brentford | 32 / 27 / 41 | Brentford | Brentford or a draw. Fulham have drawn 7 of 14, Brentford 4 of 6 away | Fulham's doubts (Sessegnon, Larsson, King) |
| 2 | Lecce v Sassuolo | 37 / 27 / 36 | Lecce, narrowly | Open, slightly Lecce. Sassuolo's away record is the worst on the card | **The date:** 5 listings say Sun 13, the card says Sat 12 |
| 3 | Metz v Reims | 36 / 27 / 37 | Reims, narrowly | Open. Metz have rest and form, Reims have better shot numbers | Daramy's fitness (Reims) |
| 4 | Nice v Lens | 40 / 26 / 34 | Nice | Nice, with goals likely | Lens's line-up after Wednesday's game v Bodø/Glimt |
| 5 | Sunderland v Forest | 31 / 31 / 39 | Forest | Forest or a draw, few goals | Sunderland's line-up after Milan on Thursday |
| 6 | Lorient v Lille | 31 / 30 / 39 | Lille | Lille or a draw, few goals | Lille after Stuttgart on Wednesday |
| 7 | Mainz v Freiburg | 39 / 26 / 35 | Mainz | **Open; the facts lean to Freiburg** | Freiburg's rotation after Thursday's game |
| 8 | Granada v Girona | 32 / 28 / 40 | Girona | **Open.** Other bookmakers have the sides level | Granada's full-backs and the kick-off time |
| 9 | Deportivo v Athletic | 30 / 28 / 42 | Athletic | Athletic, goals at both ends | Athletic's absences, all from undated reports |
| 10 | Casa Pia v Nacional | 43 / 29 / 29 | Casa Pia | **The facts are against the favourite; a draw or Nacional are live** | Casa Pia's goalkeeper and defence |
| 11 | Lillestrøm v Tromsø | 37 / 26 / 37 | Level | Open, slightly Lillestrøm, who have more at stake | Rosenborg's result, the crowd limit, and European places |
| 12 | Rennes v Monaco | 39 / 26 / 34 | Rennes | Rennes, with goals | Both line-ups after Thursday (Monaco play at Brighton) |
| 13 | Katowice v Wisła | 39 / 26 / 35 | Katowice | Katowice. Wisła have no away win this season | Nothing big |
| 14 | PAOK v Panathinaikos | 34 / 27 / 39 | Panathinaikos | Panathinaikos on quality; PAOK on venue and rest; closer than the table | Panathinaikos after Freiburg on Thursday |
| 15 | Córdoba v Castellón | 34 / 25 / 41 | Castellón | Castellón narrowly; Córdoba live at home | The kick-off time; team news not found |
| 16 | Gent v Sint-Truiden | 42 / 27 / 31 | Gent | Gent | Gent after Thun on Thursday; the postponement claim (no support found) |
| 17 | Napoli v Milan | 41 / 28 / 31 | Napoli | **Open.** The biggest gap on the card between table and price | Allegri's job, Napoli v Brugge result, a second price |

## Match by match

### 1. Fulham v Brentford (Premier League, Sat 18:00) · 32 / 27 / 41
**Numbers this season:**
- Fulham are 16th. At home they are 1-2-3 (8 scored, 10 conceded). Their last six games went D D D L D D.
- Brentford are 6th. Away they are 1-4-1 (10 scored, 8 conceded).
- Fulham have 53% of the shots on target in their games, Brentford 45% (38% away).
- Brentford score from 47% of their shots on target and stop 81% of those they face. The league norm is about 31% and 69%.

**Points to 2:**
- Bassey (Fulham captain) is suspended.
- Sessegnon, Larsson and King are doubts.
- Thiago (22 league goals last season) is back from a ban and scored against City on 5 Dec.
- Brentford have more to play for: they are 2 points off 4th, while Fulham are 1 point above 17th.

**Points to X:**
- Fulham have drawn 7 of 14, and 5 of their last 6.
- Brentford have drawn 4 of their 6 away games.

**Points to 1:**
- Brentford's results are well ahead of their shots. They lose the shot count away from home but have been finishing and saving far above the norm.

**Goals:** Fulham's home games have both teams scoring in 5 of 6.

**Adds up to:** Brentford, with a draw the clear second outcome.

### 2. Lecce v Sassuolo (Serie A) · 37 / 27 / 36
**Numbers this season:**
- Lecce are 15th. At home they are 1-0-5 (6 scored, 14 conceded) and have lost their last 4 home games.
- Sassuolo are 18th. Away they are 0-1-6 (7 scored, 17 conceded), have lost their last 5 away, and are winless in 10.

**Points to 1:**
- Sassuolo's 0.14 points per away game is worse than Lecce's 0.5 at home.
- Sassuolo's scorer Bowie is suspended after a red card at Venezia on 7 Dec (new since the card).
- Lecce beat Napoli away on 5 Dec.

**Points to 2:**
- Lecce are 20th in the home table.
- Sassuolo's new coach, D'Aversa, has had 5 games since 10 Nov.

**Stakes:** a relegation six-pointer, 4 points apart. A Sassuolo win moves them out of the bottom three.

**Goals:** Lecce went over 2.5 in 5 of 6 at home, Sassuolo in 6 of 7 away (→goals).

**Adds up to:** open, slightly Lecce.

**Check:** five listings put the game on **Sun 13 Dec**, not Sat 12, so confirm on SportPesa.

### 3. Metz v Reims (Ligue 2, not Ligue 1; Sat 22:00) · 36 / 27 / 37
**Numbers this season:**
- Metz are 5th with 23 points. At home they are 4-2-1 (15 scored, 11 conceded), and both teams have scored in all 7 home games.
- Reims are 4th with 24 points. Away they are 3-3-1 (10 scored, 6 conceded), with 3 clean sheets.
- Reims have 55% of the shots on target in their games, Metz 48%.

**Points to 1:**
- Metz have won 3 in a row under Proment, coach since 28 Sep.
- Metz have 8 days' rest against Reims' 5.
- Reims scorer Daramy limped off on 7 Dec. The coach "hopes" to have him (new since the card).

**Points to 2:**
- Reims have the better shot numbers and the better away defence.
- Metz's Pandore is suspended.

**Points to X:**
- The sides are 1 point apart, and both are in the play-off places (3rd to 5th).
- A draw keeps both there.

**Adds up to:** open. Metz are the slight lean on rest and form, Reims on shot numbers.

### 4. Nice v Lens (Ligue 1, Sat 22:45) · 40 / 26 / 34
**Numbers this season:**
- Nice are 8th. At home they are 4-2-1 (16 scored, 9 conceded).
- Lens are 11th. Away they are 2-1-3 (12 scored, 10 conceded), with **no clean sheet in 13 league games**.

**Points to 1:**
- Lens host Bodø/Glimt in the Champions League on Wed 9 Dec, then face the longest domestic trip three days later (line-up news new since the card).
- Lens lost at home to bottom side Le Havre on 5 Dec and lost 3-1 at Leipzig in their last Champions League game. Reports of their Champions League game against Como conflict: 1-1 or a 9-1 home defeat.
- Coach Digard is under crowd pressure.
- Wahi has 9 league goals and is joint top scorer.

**Points to 2:**
- Nice failed to score in 4 of 13.
- Lens have 56% of the shots on target in their games.

**Goals:** both teams scored in 6 of 7 Nice home games and in 10 of 13 Lens games (→goals).

**Adds up to:** Nice. This is one of the clearer games on the card.

### 5. Sunderland v Nottingham Forest (Premier League, Sun 17:00) · 31 / 31 / 39
**Numbers this season:**
- Sunderland are 18th. At home they are 2-1-3 with **2 goals scored in 6 games**.
- Forest are 15th. Away they are 1-3-3. They failed to score in 7 of 14.

**Points to 2:**
- Sunderland play at AC Milan on Thu 10 Dec and are described as "injury-ravaged" (line-up news new since the card).
- Forest have had 8 days' rest with no European games.

**Points to X:**
- Both are in the relegation fight, 2 points apart.
- Sunderland went under 2.5 goals in 10 of 14, Forest in 9 of 14 (→few).

**Points to 1:**
- Coach Le Bris got a reprieve after winning the derby.
- Sunderland have kept 5 clean sheets.

**Adds up to:** Forest or a draw. The draw is priced the same as a home win.

### 6. Lorient v Lille (Ligue 1, Sun 17:00) · 31 / 30 / 39
**Numbers this season:**
- Lorient are 10th. At home they are 2-2-2 (6 scored, 7 conceded), with 7 clean sheets in 13 and **10 of 13 games under 2.5 goals**.
- Lille are 6th. Away they are 3-1-2.
- Lille have 56% of the shots on target in their games, Lorient 38%.

**Points to 2:**
- Other bookmakers price Lille at 2.23–2.30, shorter than the card's 2.48.
- Lille have the better shot numbers.

**Points to X or 1:**
- Lille play at Stuttgart on Wed 9 Dec, four days before.
- Lille have 1 point from their last 9.
- Nianzou, Igamane and Tiago Santos are out.

**Adds up to:** Lille or a draw, in a low-scoring game.

### 7. Mainz v Freiburg (Bundesliga, Sun 17:30) · 39 / 26 / 35
**Numbers this season:**
- Mainz are 9th. At home they are **1-1-4** (9 scored, 13 conceded).
- Freiburg are 4th, 3 points off the top. Away they are 3-1-1.
- Freiburg have 60% of the shots on target in their games, Mainz 50%.

**Points to 2:**
- Freiburg are better on the table, away form and shots.
- US bookmakers price it at 2.45 / 3.45 / 2.55, much closer to Freiburg than the card's 2.85.

**Points to 1:**
- Freiburg host Panathinaikos on Thu 10 Dec, three days before (rotation news new since the card).
- Scherhant and Beste were out of the last squad.
- Mainz have had 8 days' rest and won 3-1 at Leipzig on 5 Dec.

**Points to 2 (more):** Mainz absences are reported for Kohr, Potulski, Mwene and Silas, from one source.

**Adds up to:** open. The card's Mainz favouritism rests mostly on Freiburg's Thursday game; the other facts lean to Freiburg.

### 8. Granada v Girona (LaLiga 2, Sun 18:15) · 32 / 28 / 40
**Numbers this season:**
- Granada are 3rd with 31 points. At home they are 5-1-1 (13 scored, 6 conceded) and have won their last 4 home games.
- Girona are 4th with 30 points. Away they are 3-1-3.
- Granada have only 42% of the shots on target in their games but stop 81% of shots on target against them (their results are ahead of their shots).

**Points to 1:**
- Granada are **unbeaten in 11**, a club record, under Pacheta.
- Granada have a full week's rest.
- Other bookmakers have the sides **level at about 2.60 each**, against the card's Girona 2.32.

**Points to 2:**
- Granada full-back Pampin is injured, with Casadesus and Angelo doubtful (new since the card).
- Girona have scored 30 goals in 17.
- Granada's shot numbers are poor.

**Points to X:**
- Third v fourth, 1 point apart.
- Both sides lose ground in the promotion race if they lose.

**Adds up to:** open. The card is more confident in Girona than other bookmakers.

**Check:** the kick-off time; sources disagree.

### 9. Deportivo La Coruña v Athletic Bilbao (LaLiga, Sun 18:15) · 30 / 28 / 42
**Numbers this season:**
- Deportivo are 12th. At home they are 2-3-2 (9 scored, 11 conceded), with both teams scoring in 80% of their games and 1 clean sheet all season.
- Athletic are 8th. Away they are 2-2-2, unbeaten in their last 5 away games.

**Points to 2:**
- Athletic are the better side.
- DraftKings (3.15/3.40/2.25) and FanDuel (3.10/3.40/2.20) both agree with the card.

**Points to 1:**
- **Aubameyang is fit.** He has 7 of Deportivo's 19 league goals and scored the winner on 5 Dec.
- Athletic's reported absences (Vivian, Yeray, Yuri, Guruzeta) come from undated reports.

**Rest:** about even. Deportivo have 8 days, Athletic 7.

**Adds up to:** Athletic, with goals at both ends.

**Check:** the kick-off time; sources disagree.

### 10. Casa Pia v Nacional (Liga Portugal, Sun 18:30) · 43 / 29 / 29
**Numbers this season:**
- Casa Pia are 15th. At home they are **0-1-5, with 2 goals scored and 16 conceded**, the worst home record in the league. They have 31% of the shots on target in their home games.
- Nacional are 13th. Away they are 1-1-4 (6 scored, 10 conceded).

**Points to 2 or X:**
- Casa Pia's home record.
- Sousa is suspended.
- Goalkeeper André Gomes was injured on 6 Dec (new since the card).
- Both sides average 1 goal a game or less (→few, →X).

**Points to 1:**
- Nacional lost 0-4 to Benfica on 5 Dec.
- Nacional have only 36% of the shots on target in their games.
- Kalshi agrees with the card at 43%.

**Stakes:** Casa Pia are 1 point above the relegation play-off place. Nacional are 3 points above Casa Pia.

**Adds up to:** of all 17, the game where the facts most contradict the card's favourite. A draw or Nacional are live.

### 11. Lillestrøm v Tromsø (Eliteserien, last round, Sun 19:00) · 37 / 26 / 37
**Numbers this season:**
- Lillestrøm are 4th with 51 points. At home they are 8-1-5. They won 5 straight, then lost 0-4 at Kristiansund on 6 Dec.
- Tromsø are 5th with 47 points. Away they are 4-4-6. They beat Start 5-0 on 6 Dec.
- Both have played 29 of 30 games, so 13 Dec as the last round fits the league data.

**Stakes, worked out from the table:**
- Lillestrøm are level on points with Rosenborg, but Rosenborg's goal difference is 18 better. Lillestrøm can finish **3rd only by winning while Rosenborg fail to win**; otherwise they finish 4th.
- Tromsø can only finish 5th or 6th. Molde pass them only if Molde win and Tromsø lose.
- Whether 3rd place earns a European spot is not verified. That depends on Norway's slots and the cup winner.

**Points to 1:** Lillestrøm's home form, and their chance of 3rd place.

**Points to 2:**
- A half-capacity crowd (about 5,200) as a fans' penalty, reported once and unconfirmed.
- Tromsø won 3 of the last 5 meetings.

**Adds up to:** open, slightly Lillestrøm if 3rd place matters.

### 12. Rennes v Monaco (Ligue 1, Sun 19:15) · 39 / 26 / 34
**Numbers this season:**
- Rennes are 9th. At home they are 5-1-1 (18 scored, 10 conceded), with 59% of the shots on target in their home games.
- Monaco are 5th. Away they are 3-2-2.
- Over 2.5 goals in 85% of Rennes games.

**Points to 1:**
- Lepaul has 11 goals, top of Ligue 1, including a double against Brest.
- Brunner is out for about 3 months; Golovin, Salisu and Köhn are doubts.
- Monaco fly back from Brighton after Thursday's game.
- Other prices (Rennes 2.20–2.40) agree with the card.

**Points to 2 or X:**
- **Coach Haise was sacked on 27 Nov.** Interim coach Tambouret won his first game 4-3.
- Goalkeeper Samba is out after hip surgery.
- Camara, Rongier and Frankowski are out.
- Rennes play Dinamo Zagreb on Thursday.
- Rennes stop only 58% of the shots on target they face.

**Adds up to:** Rennes, with goals likely.

### 13. GKS Katowice v Wisła Kraków (Ekstraklasa, Sun 19:30) · 39 / 26 / 35
**Numbers this season:**
- Katowice are 9th with 25 points. At home they are 5-1-2 (17 scored, 9 conceded), and they have drawn only once in 17.
- Wisła are 8th with 26 points. Away they are **0-4-5**, the latest a 0-1 at Zagłębie on 4 Dec. Coach Jop criticised the team's intensity afterwards.

**Points to 1:** the venue records.

**Points to 2:** Wisła won the July meeting 2-1.

**Points to X:** the last round before the winter break, mid-table, 1 point apart.

**Correction:** the "Zrelak out after ankle surgery" report dates from **2024**. His current status is not found.

**Adds up to:** Katowice.

### 14. PAOK v Panathinaikos (Greek Super League, Sun 20:30) · 34 / 27 / 39
**Numbers this season:**
- PAOK are 4th with 25 points. At home they are 6-0-1 (17 scored, 5 conceded), with 68% of the shots on target in their home games.
- Panathinaikos are 1st with 36 points, at 12-0-1. Away they are 5-0-1, with 77% of the shots on target in their games and 5 goals conceded in 13.
- Panathinaikos won 3-1 against PAOK in Athens on 6 Sep.

**Points to 2:**
- Panathinaikos are 11 points clear.
- They have the best shot numbers on the card.
- PAOK have a long injury list; the count is unverified.

**Points to 1 or X:**
- Panathinaikos play at Freiburg on Thursday, then fly to Thessaloniki for a Sunday game.
- Van Drongelen is out for 4–5 weeks.
- PAOK have no European game this week.
- At Toumba last season PAOK won 2-0 and drew 0-0.
- It is a big rivalry.

**Adds up to:** Panathinaikos on quality, but closer than the table suggests; a draw is live.

### 15. Córdoba v Castellón (LaLiga 2, Sun 20:30) · 34 / 25 / 41
**Numbers this season:**
- Córdoba are 6th. At home they are 6-0-2 (18 scored, 9 conceded), have won their last 4 home games, and have scored 16 in their last 5 games.
- Castellón are 2nd. They have **conceded 5 goals in 16, with 11 clean sheets**. Away they are 6-2-1 (12 scored, 4 conceded), unbeaten in 9.

**Points to 2:** the best defence in the league, and their form.

**Points to 1:**
- Córdoba's home attack.
- Córdoba are unbeaten in the 4 meetings found (3 wins, 1 draw).
- Castellón stop 89% of shots on target against them, a rate that rarely lasts.

**Goals:** a strong attack against a strong defence. The goal lines are split.

**Adds up to:** Castellón narrowly, with Córdoba live.

**Check:** the kick-off time is unresolved, and no team news was found.

### 16. Gent v Sint-Truiden (Pro League, Sun 21:15) · 42 / 27 / 31
**Numbers this season:**
- Gent are 4th. At home they are **6-0-0, with 2 goals conceded**.
- Sint-Truiden are 13th, 1 point above 16th. Away they are 1-2-3, have conceded in every away game, and have the worst goalkeeping record on the card (they stop 53% of shots on target against them).

**Points to 1:** the venue records.

**Points to X or 2:**
- Gent play at Thun in Switzerland on Thursday, then have 3 days.
- Gent have scored 6 goals in their last 5.
- Injuries reported for Burgess and De Vlieger are undated.
- Sint-Truiden won at Gent in Nov 2025.
- New Sint-Truiden coach De Roeck has drawn 2-2 and 3-3.

**Postponement:** the "could be postponed" report is undated and nothing supports it.

**Adds up to:** Gent.

### 17. Napoli v AC Milan (Serie A, Sun 22:45) · 41 / 28 / 31
**Numbers this season:**
- Napoli are 9th with 19 points. At home they are 3-2-2. They have scored **2 goals in their last 5**, while having **62% of the shots on target** in their games but scoring from only 23% of them (the norm is 31%).
- Milan are 4th with 33 points, at 10-3-1. Away they are 4-3-0, with 5 straight wins, scoring from 46% of their shots on target.

**Points to 1:**
- Napoli's shot numbers. The price follows them, and the test above shows they are already priced.
- Milan play Sunderland on Thursday, leaving 3 days' rest against Napoli's 5.
- Napoli won the last meeting 1-0 at home in April 2026.

**Points to 2:**
- The table, form and finishing.
- **Allegri's job:** reports from 5–6 Dec say De Laurentiis wants him to resign, while others say the owner backs him. A sacking before Sunday would be new since the card.

**Adds up to:** open. This is the biggest gap on the card between table and price. No second bookmaker price has been found.

**Check:** Napoli v Brugge (Tue), Allegri's press conference, and a market price.

## What is still missing
- **Players:** 2026-27 scorer and assist tables, apart from Wahi and Lepaul.
- **Prices:** over/under 2.5 prices, and any second price for games 2, 3, 10, 11, 13, 14, 15, 16 and 17.
- **Press:** preview press conferences, all due Thu–Fri.
- **Schedule:** kick-off times for games 8, 9 and 15.

Recheck after the European games, on Fri 11 or Sat 12 Dec.
