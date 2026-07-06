import fastf1
import pandas as pd

fastf1.Cache.enable_cache("cache")

schedule = fastf1.get_event_schedule(2024)

# Remove testing events
schedule = schedule[schedule["EventFormat"] != "testing"]

data = []

for race in schedule["EventName"]:

    import fastf1
    import pandas as pd

    # Enable cache
    fastf1.Cache.enable_cache("cache")

    # Get 2024 schedule
    schedule = fastf1.get_event_schedule(2024)

    # Remove pre-season testing
    schedule = schedule[schedule["EventFormat"] != "testing"]

    # Empty list to store data
    data = []

    # Loop through every race
    for _, event in schedule.iterrows():

        race = event["EventName"]
        country = event["Country"]
        location = event["Location"]

        print(f"\nProcessing {race}...")

        try:
            # Load race session
            session = fastf1.get_session(2024, race, "R")

            session.load(
                telemetry=False,
                weather=False
            )

            # Charles Leclerc's race result
            leclerc = session.results[
                session.results["Abbreviation"] == "LEC"
                ]

            # Charles Leclerc's laps
            laps = session.laps.pick_drivers("LEC")

            # Extract values
            grid = leclerc["GridPosition"].iloc[0]
            finish = leclerc["Position"].iloc[0]
            points = leclerc["Points"].iloc[0]

            avg_lap = laps["LapTime"].mean()
            fastest_lap = laps["LapTime"].min()

            # Add one row to dataset
            data.append({
                "Race": race,
                "Country": country,
                "Location": location,
                "GridPosition": grid,
                "FinishPosition": finish,
                "PositionChange": grid - finish,
                "Points": points,
                "AverageLapTime": avg_lap.total_seconds(),
                "FastestLapTime": fastest_lap.total_seconds(),
                "LapsCompleted": len(laps)
            })

        except Exception as e:
            print(f"Skipped {race}: {e}")

    # Create DataFrame
    df = pd.DataFrame(data)

    # Save dataset
    df.to_csv("leclerc_2024.csv", index=False)

    print("\n========================================")
    print("Dataset created successfully!")
    print("Saved as: leclerc_2024.csv")
    print("========================================\n")

    print(df.head())

    print("\nTotal races collected:", len(df))
df = pd.DataFrame(data)

df.to_csv("leclerc_2024.csv", index=False)

print("\nDataset saved successfully!")
print(df.head())