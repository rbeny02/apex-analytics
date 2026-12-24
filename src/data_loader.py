from fastf1.ergast import Ergast


def get_race_results(season, round_number):
    """Fetch and process race results for a given season and round."""

    ergast = Ergast()

    # Fetch race results
    response = ergast.get_race_results(
        season=season,
        round=round_number
    )

    if not response.content:
        raise ValueError("No race results available.")

    results = response.content[0]

    # Select relevant columns
    selected_columns = [
        "position",
        "driverCode",
        "givenName",
        "familyName",
        "constructorName",
        "grid",
        "points",
        "status",
        "fastestLapTime"
    ]

    race_results = results[selected_columns].copy()

    # Create full driver name
    race_results["driver"] = (
        race_results["givenName"] + " " + race_results["familyName"]
    )

    # Calculate positions gained or lost
    race_results["positions_gained"] = (
        race_results["grid"] - race_results["position"]
    )

    return race_results

def get_race_schedule(season):
    """Fetch the Formula 1 race calendar for a given season."""

    ergast = Ergast()

    schedule = ergast.get_race_schedule(season=season)

    selected_columns = [
        "round",
        "raceName",
        "circuitName",
        "country",
        "raceDate"
    ]

    return schedule[selected_columns].copy()

if __name__ == "__main__":
    results = get_race_results(2024, 16)

    print(results.to_string(index=False))