import time
from pathlib import Path
from nba_api.stats.endpoints import leaguegamelog

seasons = [
    "2019-20",
    "2020-21",
    "2021-22",
    "2022-23",
    "2023-24"
]

for season in seasons:

    filename = f"nba_{season.replace('-', '_')}_raw.xlsx"

    if Path(filename).exists():
        print(f"{filename} already exists. Skipping...")
        continue

    print(f"\nDownloading {season} NBA data...")

    games = leaguegamelog.LeagueGameLog(
        season=season,
        season_type_all_star="Regular Season",
        timeout=60
    )

    df = games.get_data_frames()[0]

    print(f"Number of rows: {len(df)}")
    print(f"Number of games: {df['GAME_ID'].nunique()}")

    df.to_excel(filename, index=False)

    print(f"Saved: {filename}")

    time.sleep(5)

print("\nAll seasons downloaded successfully!")