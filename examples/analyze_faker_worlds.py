# SPDX-License-Identifier: MIT
"""Summarize Faker's archived Worlds games using only the Python standard library."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

GAMES_PATH = Path(__file__).resolve().parents[1] / "data" / "faker-worlds-games.csv"


def duration_seconds(game):
    minutes, seconds = map(int, game["duration"].split(":"))
    return minutes * 60 + seconds


def main():
    with GAMES_PATH.open(encoding="utf-8", newline="") as handle:
        games = list(csv.DictReader(handle))

    champions = Counter(game["faker_champion"] for game in games)
    top_champions = sorted(champions.items(), key=lambda item: (-item[1], item[0]))[:10]
    print(f"Top 10 Faker champions across {len(games)} archived Worlds games")
    for champion, count in top_champions:
        print(f"  {champion}: {count}")

    games_by_stage = defaultdict(list)
    for game in games:
        games_by_stage[game["stage"]].append(game)

    print("\nFaker team win rate by tournament stage")
    for stage, stage_games in sorted(games_by_stage.items()):
        wins = sum(game["faker_outcome"] == "win" for game in stage_games)
        total = len(stage_games)
        print(f"  {stage}: {wins}/{total} ({wins / total:.1%})")

    print("\nArchived game duration extremes")
    for label, select in (("Longest", max), ("Shortest", min)):
        extreme = select(map(duration_seconds, games))
        tied_games = sorted(
            (game for game in games if duration_seconds(game) == extreme),
            key=lambda game: game["game_id"],
        )
        for game in tied_games:
            print(
                f"  {label}: {game['duration']} | {game['year']} {game['stage']} | "
                f"{game['team']} vs {game['opponent']}, game {game['game_number']} | "
                f"{game['game_id']}"
            )


if __name__ == "__main__":
    main()
