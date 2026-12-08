# High School QB Passing Analysis

This project compares fall 2025 senior varsity passing production across quarterbacks in CollegeFootballData's 2026 recruiting class. It combines recruiting records with sourced high school box-score totals, then ranks passing production across star bands. The question is which quarterbacks produced at a high level, including players whose CFBD recruiting rating was blank.

## Data and coverage

- **Recruiting.** The national CFBD pull contained 255 records labeled QB for the 2026 recruiting class. CFBD supplied names, schools, recruiting positions, and star ratings. [CFBD recruiting data documentation](https://api.collegefootballdata.com/data-availability).
- **High school production.** We matched players by name, school, state, and recruiting class. We checked the fall 2025 senior season on player profiles, school season reports, league records, and local coverage. The stats CSV stores the profile URL and source notes. Conflicting totals and partial source coverage are documented where identified.
- **Coverage.** We assembled 244 player rows from 26 initial lookups and 218 additional rows. Eight recruits had no verified senior stats and three had junior-season records due to reclassification. The lookup log records those outcomes. Of the 244 rows, 206 support both score inputs.

| CFBD recruiting band | Player rows | Both metrics available | Published leaderboard rows |
|---|---:|---:|---:|
| 2 stars | 4 | 4 | 4 |
| 3 stars | 176 | 152 | 10 |
| 4 stars | 26 | 19 | 10 |
| 5 stars | 4 | 4 | 4 |
| Rating blank | 34 | 27 | 10 |
| **Total** | **244** | **206** | **38** |

## Scoring

1. Calculate NCAA passing efficiency as `(8.4 × passing yards + 100 × completions + 330 × passing TDs − 200 × interceptions) ÷ attempts`.
2. Calculate passing yards per game as `passing yards ÷ games played`. Missing inputs leave the associated metric blank.
3. Rank each metric separately across the same 206-player pool. On each 0–100 percentile scale, the bottom rank gets 0, the top rank gets 100, and ties share their average rank.
4. Calculate the passing score as `0.60 × efficiency percentile + 0.40 × yards-per-game percentile`. Use recruiting stars to group the rankings after scoring. Take up to 10 players per band, breaking score ties by raw efficiency and then by player name.

The 60/40 weights are a project choice. Passing yards contribute to both components. The cohort has no minimum-attempt cutoff, and the score has no opponent-strength, team, or scheme adjustment. The comparison pool represents CFBD-tagged QB recruits with both metrics available. Blank CFBD ratings indicate missing ratings in the recruiting pull.

## Results

![2025 senior QB passing-score leaders by recruiting band](outputs/charts/qb_passing_score_by_star_2025.png)

![2025 senior QB top 10 by total passing yards](outputs/charts/qb_top10_passing_yards_2025.png)

The yards chart ranks reported season totals across the full stats table. It can include players with other missing inputs.

- **Keisean Henderson** led the composite pool at **97.95**. **Jett Thomalla** led the 4-star band at **97.46**, and **Kaedyn Marable** led the 3-star band at **96.88**.
- **Tradon Bessinger** led the dataset in total passing yards with **4,313**. **Angelo Renda** followed with **4,266**, and **Brady Jay** had **4,207**.
- **Nate Dahle** ranked **5th of 206** at **94.15** with a blank CFBD rating. He threw for **4,005 yards, 54 TDs, and 6 INTs** on 352 attempts and signed with Weber State. [Senior stat line](https://www.maxpreps.com/ut/millville/ridgeline-riverhawks/athletes/nate-dahle/football/stats/?careerid=nce3kvd70mdl5) · [Weber State bio](https://weberstatesports.com/sports/football/roster/dahle-nate/8885).
- **Dane Eisenmenger** ranked **13th** at **87.61** with a blank CFBD rating, and **Vashaun Coulon** ranked **18th** at **85.76**. Eisenmenger's reported senior totals vary by source. **Bodhi Wolford** ranked **12th** at **88.10** on just 17 attempts from one recorded game, and a conference box score documents another appearance. His score illustrates the risk of comparing partial stat lines with full seasons. [Eisenmenger high school profile](https://www.maxpreps.com/il/tolono/tolono-unity-rockets/athletes/dane-eisenmenger/football/stats/?careerid=vks4jpl6rs877) · [Coulon high school profile](https://www.maxpreps.com/la/new-orleans/st-augustine-purple-knights/athletes/vashaun-coulon/football/stats/?careerid=okva3nk6u2eee) · [Wolford profile](https://www.maxpreps.com/oh/jackson/jackson-ironman-ironladies/athletes/bodhi-wolford/football/stats/?careerid=4ui1vbd4kvr11) · [Conference box score](https://facsports.org/fbGameStats.aspx?gameid=507068).

### Recruiting case study: Dane Eisenmenger

Eisenmenger threw for **545 yards and seven TDs** in the Illinois Class 3A state title game on **November 28, 2025**. Division II Central Missouri announced his signing on **February 4, 2026**. Illinois announced his flip on **June 10, 2026**. WCIA reported that the title-game performance brought more attention from college coaches. The date of Illinois's first offer remains unverified. [IHSA records](https://www.ihsa.org/data/fb/records/tindiv.htm) · [Title-game date](https://www.nfhsnetwork.com/events/ihsa/gam42b4e0a376) · [Central Missouri signing announcement](https://ucmathletics.com/news/2026/2/4/mules-football-announces-talented-2026-recruiting-class-on-national-signing-day.aspx) · [Illinois flip coverage](https://illiniguys.com/staying-in-the-217-illinois-flips-unity-hs-quarterback-dane-eisenmenger/) · [WCIA coverage](https://www.aol.com/articles/dream-long-time-unity-eisenmenger-213337000.html).

Rivals later displayed an **85** service grade and an **81.67** Industry composite. The first publication date and his grade before the Illinois flip remain unverified. Rivals' published methodology gives FBS signees a minimum of three stars, so the timing matters for any study of what recruiters knew before signing. 247Sports shows `N/A` on his high school profile. [Rivals comparison](https://www.on3.com/rivals/rankings/industry-comparison/football/2026/?position=qb&state=il) · [Rivals methodology](https://www.on3.com/rivals/news/rivals-football-prospect-rankings-methodology/) · [247Sports profile](https://247sports.com/player/dane-eisenmenger-46150833/high-school-316627/).

## Reproduce the analysis

Run these commands from the project root with the virtual environment active. The scoring pipeline starts from the reviewed input, `data/raw/qb_senior_stats_2025_rechecked.csv`.

```powershell
python -m pip install matplotlib==3.11.2
python .\scripts\calculate_qb_metrics.py
python .\scripts\rank_qb_passing.py
python .\scripts\plot_qb_passing.py
```

| Output | Path |
|---|---|
| Player-level metrics and missing values | `data/processed/qb_senior_stats_2025_metrics.csv` |
| Top passing scores by recruiting band | `data/processed/qb_passing_top10_by_star_2025.csv` |
| Composite and total-yards figures | `outputs/charts/` |

The optional collector, `scripts/get_cfbd_recruits.py`, uses `requests`, `python-dotenv`, and a local `.env` containing `CFBD_API_KEY`. The high school dataset is a sourced research input assembled through player and season-stat lookups. `scripts/match_qb_recruits.py` records the earlier join pilot.
