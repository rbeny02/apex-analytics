import pandas as pd


def format_lap_time(lap_time):
    """Format a lap time as minutes, seconds and milliseconds."""

    if pd.isna(lap_time):
        return "—"

    total_milliseconds = round(lap_time.total_seconds() * 1000)

    minutes = total_milliseconds // 60000
    seconds = (total_milliseconds % 60000) // 1000
    milliseconds = total_milliseconds % 1000

    return f"{minutes}:{seconds:02d}.{milliseconds:03d}"