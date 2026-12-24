from html import escape
from src.formatters import format_lap_time
from src.team_colors import get_team_color
import streamlit as st
import pandas as pd

def render_metric_card(label, value, description, color):
    """Render a custom dashboard metric card."""

    st.markdown(
        f"""
        <div class="metric-card" style="--accent: {color};">
            <div class="metric-label">
                {escape(str(label))}
            </div>
            <div class="metric-value">
                {escape(str(value))}
            </div>
            <div class="metric-description">
                {escape(str(description))}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def style_team(team):
    """Apply the corresponding team color."""

    color = get_team_color(team)

    return f"color: {color}; font-weight: bold;"


def style_position_change(value):
    """Apply a color based on positions gained or lost."""

    if pd.isna(value):
        return "color: #A1A1AA;"

    if value > 0:
        return "color: #00E676; font-weight: bold;"

    elif value < 0:
        return "color: #FF4545; font-weight: bold;"

    return "color: #A1A1AA;"


def render_classification(results):
    """Display a formatted and styled race classification."""

    classification = results[
        [
            "position",
            "driver",
            "constructorName",
            "grid",
            "positions_gained",
            "points",
            "fastestLapTime",
            "status"
        ]
    ].copy()

    # Exclude invalid grid positions from position changes
    classification.loc[
        classification["grid"] <= 0,
        "positions_gained"
    ] = pd.NA

    # Format lap times
    classification["fastestLapTime"] = (
        classification["fastestLapTime"].apply(format_lap_time)
    )

    # Rename columns for display
    classification = classification.rename(
        columns={
            "position": "POS",
            "driver": "DRIVER",
            "constructorName": "TEAM",
            "grid": "GRID",
            "positions_gained": "+/-",
            "points": "PTS",
            "fastestLapTime": "FASTEST LAP",
            "status": "STATUS"
        }
    )

    # Apply team and position colors
    styled_table = (
        classification.style
        .map(style_team, subset=["TEAM"])
        .map(style_position_change, subset=["+/-"])
        .format({
            "+/-": lambda value: (
                f"{value:+.0f}" if value != 0 else "0"
            ),
            "PTS": "{:g}"
        }, na_rep="—")
    )

    st.dataframe(
        styled_table,
        hide_index=True,
        width="stretch",
        height=600
    )    