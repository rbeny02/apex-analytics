import pandas as pd
import pytest

from src.formatters import format_lap_time


@pytest.mark.parametrize(
    "seconds, expected",
    [
        (81.432, "1:21.432"),
        (0, "0:00.000"),
        (65.007, "1:05.007"),
        (145.678, "2:25.678"),
        (60, "1:00.000"),
        (59.999, "0:59.999"),
        (90.5, "1:30.500"),
        (119.9996, "2:00.000")
    ]
)
def test_format_lap_time(seconds, expected):
    """Verify lap time formatting for different inputs."""

    lap_time = pd.Timedelta(seconds=seconds)

    assert format_lap_time(lap_time) == expected


def test_missing_lap_time():
    """Verify behavior when lap time is missing."""

    assert format_lap_time(pd.NaT) == "—"