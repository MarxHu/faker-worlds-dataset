# Faker Worlds Match & Replay Dataset (2013–2026)

An open dataset of **90 series, 184 archived games, and 11 League of Legends World Championship appearances** by esports player **Lee 'Faker' Sang-hyeok**, who played for SK Telecom T1 and T1. The Faker.js mock-data library is unrelated.

Look up Faker's Worlds champion picks, game results, 5v5 rosters, venues, and official YouTube replays, or compare tournament results across his appearances.

## Interactive Web App & Companion Guides

- [Interactive Spoiler-Free Replay Browser & Live Stream Hub](https://onlyfaker.com/matches/watch/)
- [Year-by-Year Six Worlds Championships Breakdown](https://onlyfaker.com/story/worlds-year-by-year/)
- [Faker vs. Chovy: Titles, Worlds Record & Career Comparison](https://onlyfaker.com/story/faker-vs-chovy/)
- [Faker vs. Ruler: Four Series That Defined an Era (2016–2023)](https://onlyfaker.com/story/faker-vs-ruler/)
- [Complete Honors, Medals & Records Archive](https://onlyfaker.com/honors/)
- [All 10 Official Faker Skins (3D Models & Availability)](https://onlyfaker.com/story/faker-skins/)
- [Faker Mouse Specs & LoL eDPI Converter](https://onlyfaker.com/story/faker-gear-razer/)

## Worlds appearances

| Year | Team | Deepest stage | Result | Series W–L | Archived games | Game W–L |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 2013 | SK Telecom T1 | Final | Champion | 10–1 | 18 | 15–3 |
| 2015 | SK Telecom T1 | Final | Champion | 7–0 | 12 | 11–1 |
| 2016 | SK Telecom T1 | Final | Champion | 8–1 | 20 | 14–6 |
| 2017 | SK Telecom T1 | Final | Runner-up | 7–2 | 19 | 11–8 |
| 2019 | SK Telecom T1 | Semifinal | Semifinalist | 6–2 | 14 | 9–5 |
| 2021 | T1 | Semifinal | Semifinalist | 6–2 | 14 | 10–4 |
| 2022 | T1 | Final | Runner-up | 7–2 | 18 | 13–5 |
| 2023 | T1 | Final | Champion | 6–1 | 15 | 13–2 |
| 2024 | T1 | Final | Champion | 6–1 | 17 | 13–4 |
| 2025 | T1 | Final | Champion | 7–2 | 24 | 17–7 |
| 2026 | T1 | Semifinal | Semifinalist | 4–2 | 13 | 8–5 |

Series totals use the recorded full series scores. Game totals and champion counts use archived game rows. The 2015 semifinal ended 3–0 and has one archived replay, game 3. The source snapshot was checked on 2026-12-04. Two source durations use 60 seconds. The exports normalize `33:60` to `34:00` (2022 semifinal, game 2) and `37:60` to `38:00` (2023 semifinal, game 2).

## Files and schema

The UTF-8 resources and their field types are described in the [Frictionless Data Package descriptor](datapackage.json).

| File | Row unit | Key |
| --- | --- | --- |
| [faker-worlds-series.json](data/faker-worlds-series.json) | Series with nested archived games | `id` |
| [faker-worlds-games.csv](data/faker-worlds-games.csv) | Archived game | `game_id` |
| [faker-worlds-seasons.csv](data/faker-worlds-seasons.csv) | Worlds appearance | `year` |

**Series JSON.** Each record has `id`, `year`, `date`, `stage`, `team`, `opponent`, `score`, `bestOf`, `venue`, `city`, and `games`. The date uses the venue's local calendar date (`YYYY-MM-DD`). The score is a pair of game-win counts in team and opponent order. Each nested game stores `id`, `number`, `fakerChampion`, `duration` (`M:SS`), `winner`, `teamRoster`, `opponentRoster`, and `youtubeReplay`. Each roster contains five handles in source order. Each replay has `url`, `channel`, `startSeconds`, and `endSeconds`. Offsets are in seconds from the beginning of the video. A zero start means playback from the beginning, and a null end means the archive supplies no end offset. Several games can share a video URL, so use the game ID as the identifier.

**Games CSV.** Columns are `game_id`, `series_id`, `year`, `date`, `stage`, `best_of`, `team`, `opponent`, `series_score`, `game_number`, `faker_champion`, `duration`, `game_winner`, `faker_outcome`, `team_roster`, `opponent_roster`, `venue`, `city`, and `youtube_replay_url`. Join `series_id` to the series JSON `id` and `game_id` to a nested game `id` for replay offsets. The score is written team-first as `W-L` using numeric counts. `faker_outcome` is `win` or `loss` from Faker's team perspective. Both rosters are JSON arrays encoded in CSV cells.

**Seasons CSV.** Columns are `year`, `team`, `deepest_stage`, `tournament_result`, `archived_series_wins`, `archived_series_losses`, `archived_games`, `archived_game_wins`, `archived_game_losses`, and `top_champions`. The final field is a JSON array of up to three objects with `champion` and `games` keys, sorted by pick count descending and champion name ascending.

## Quick start

Run the [standard-library Python 3 example](examples/analyze_faker_worlds.py) for Faker's ten most-played champions, game win rates by stage, and game duration extremes.

```sh
python3 examples/analyze_faker_worlds.py
```

Use pandas to compare game win rates by stage across appearances.

```python
import pandas as pd

games = pd.read_csv("data/faker-worlds-games.csv")
wins = games.assign(win=games["faker_outcome"].eq("win"))
print(wins.groupby(["year", "stage"])["win"].agg(games="size", win_rate="mean"))
```

Use jq to pull replay links and start offsets for 2024.

```sh
jq -r '.[] | select(.year == 2024) | .games[]
  | [.id, .fakerChampion, .youtubeReplay.url, .youtubeReplay.startSeconds] | @tsv' \
  data/faker-worlds-series.json
```

## Citation and license

When citing, use *Faker Worlds Match & Replay Dataset (2013–2026)*, derived from OnlyFaker Worlds Watch, source snapshot checked 2026-12-04. Include the file name and the revision you used. [OnlyFaker Worlds Watch](https://onlyfaker.com/matches/watch/)

Match records were adapted from Leaguepedia under CC BY-SA 3.0. This release selects public match fields, restructures replay and roster metadata, and adds game and season tables. The example Python script uses the MIT License. [Leaguepedia](https://lol.fandom.com/wiki/Faker) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) · [License notice](LICENSE)
