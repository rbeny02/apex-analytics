from fastf1.ergast import Ergast


class DataUnavailableError(Exception):
    """Raised when requested race data is unavailable."""


def get_race_results(season, round_number):
    """Fetch and process race results for a given season and round."""

    ergast = Ergast()

    response = ergast.get_race_results(
        season=season,
        round=round_number
    )

    if not response.content:
        raise DataUnavailableError("No race results available.")

    results = response.content[0]

    if results.empty:
        raise DataUnavailableError("Race results are empty.")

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

    # Create full driver names
    race_results["driver"] = (
        race_results["givenName"]
        + " "
        + race_results["familyName"]
    )

    # Calculate net position changes
    race_results["positions_gained"] = (
        race_results["grid"] - race_results["position"]
    )

    return race_results


def get_race_schedule(season):
    """Fetch the Formula 1 race calendar for a given season."""

    ergast = Ergast()

    schedule = ergast.get_race_schedule(season=season)

    if schedule.empty:
        raise DataUnavailableError("No race calendar available.")

    selected_columns = [
        "round",
        "raceName",
        "circuitName",
        "country",
        "raceDate"
    ]

    return schedule[selected_columns].copy()