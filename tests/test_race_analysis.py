import pandas as pd
import pytest

from src.race_analysis import get_race_statistics, get_team_points


@pytest.fixture
def sample_results():
    """Create sample race results for unit testing."""

    return pd.DataFrame({
        "driver": [
            "Charles Leclerc",
            "Oscar Piastri",
            "Lando Norris",
            "Carlos Sainz"
        ],
        "constructorName": [
            "Ferrari",
            "McLaren",
            "McLaren",
            "Ferrari"
        ],
        "position": [1, 2, 3, 4],
        "grid": [4, 2, 1, 3],
        "positions_gained": [3, 0, -2, -1],
        "points": [25, 18, 15, 0],
        "fastestLapTime": [
            pd.Timedelta(seconds=82.500),
            pd.Timedelta(seconds=82.100),
            pd.Timedelta(seconds=81.432),
            pd.Timedelta(seconds=83.200)
        ],
        "status": [
            "Finished",
            "Finished",
            "Finished",
            "Engine"
        ]
    })

def test_race_winner(sample_results):
    """Verify that the correct race winner is identified."""

    stats = get_race_statistics(sample_results)

    assert stats["winner"]["driver"] == "Charles Leclerc"

def test_fastest_lap(sample_results):
    """Verify that the fastest driver is identified."""

    stats = get_race_statistics(sample_results)

    assert stats["fastest_driver"]["driver"] == "Lando Norris"


def test_biggest_gainer(sample_results):
    """Verify the driver who gained the most positions."""

    stats = get_race_statistics(sample_results)

    assert stats["biggest_gainer"]["driver"] == "Charles Leclerc"
    assert stats["biggest_gainer"]["positions_gained"] == 3


def test_retirements(sample_results):
    """Verify that mechanical retirements are counted."""

    stats = get_race_statistics(sample_results)

    assert stats["retirements"] == 1
    assert "Carlos Sainz" in stats["retired_drivers"]


def test_team_points(sample_results):
    """Verify the total points scored by each constructor."""

    team_points = get_team_points(sample_results)

    ferrari = team_points.loc[
        team_points["constructorName"] == "Ferrari", "points"
    ].iloc[0]

    mclaren = team_points.loc[
        team_points["constructorName"] == "McLaren", "points"
    ].iloc[0]

    assert ferrari == 25
    assert mclaren == 33  
def test_no_retirements(sample_results):
    """Verify a race without retirements."""

    sample_results["status"] = "Finished"

    stats = get_race_statistics(sample_results)

    assert stats["retirements"] == 0
    assert stats["retired_drivers"] == []


def test_missing_lap_times(sample_results):
    """Verify behavior when lap times are unavailable."""

    sample_results["fastestLapTime"] = pd.NaT

    stats = get_race_statistics(sample_results)

    assert stats["fastest_driver"] is None


def test_lapped_drivers(sample_results):
    """Verify that lapped drivers are not counted as retirements."""

    sample_results["status"] = [
        "Finished",
        "Finished",
        "+1 Lap",
        "+2 Laps"
    ]

    stats = get_race_statistics(sample_results)

    assert stats["retirements"] == 0      