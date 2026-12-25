import logging
from pathlib import Path

import requests
import streamlit as st

from src.cache import get_cached_results, get_cached_schedule
from src.circuit_data import get_circuit_data
from src.components import render_metric_card, render_classification
from src.data_loader import DataUnavailableError
from src.formatters import format_lap_time
from src.race_analysis import get_race_statistics, get_team_points
from src.team_colors import get_team_color
from src.visualizations import (
    create_position_change_chart,
    create_team_points_chart,
    create_circuit_map
)


# Configure logging
logger = logging.getLogger(__name__)


# Page configuration
st.set_page_config(
    page_title="Apex Analytics",
    page_icon="🏁",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Load custom CSS
def load_css():
    """Load custom application styles."""

    css_path = Path(__file__).parent / "assets" / "style.css"

    with open(css_path, encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# Sidebar
with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            APEX<span class="brand-accent">.</span>
        </div>

        <div class="brand-subtitle">
            ANALYTICS
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("SESSION")

    # Season selector
    season = st.selectbox(
        "Season",
        [2026, 2025, 2024, 2023, 2022],
        index=2
    )

    # Load race calendar
    try:
        schedule = get_cached_schedule(season)

    except DataUnavailableError:
        st.warning("No calendar available for this season.")
        st.stop()

    except requests.RequestException:
        logger.exception("Calendar connection error.")
        st.error("Unable to connect to the data provider.")
        st.stop()

    except Exception:
        logger.exception("Unexpected calendar loading error.")
        st.error("Unable to load the race calendar.")
        st.stop()

    # Get available races
    race_names = schedule["raceName"].tolist()

    # Grand Prix selector
    selected_race = st.selectbox(
        "Grand Prix",
        race_names,
        index=race_names.index("Italian Grand Prix")
        if "Italian Grand Prix" in race_names else 0
    )

    # Extract selected race information
    race_info = schedule[
        schedule["raceName"] == selected_race
    ].iloc[0]

    round_number = int(race_info["round"])
    circuit_name = race_info["circuitName"]
    country = race_info["country"]

    st.divider()

    st.caption("APEX ANALYTICS · V0.1")


# Load race data
with st.spinner("Loading race data..."):

    try:
        race_results = get_cached_results(
            season,
            round_number
        )

    except DataUnavailableError:
        st.info("Race results are not available yet.")
        st.stop()

    except requests.RequestException:
        logger.exception("Race results connection error.")
        st.error("Unable to connect to the data provider.")
        st.stop()

    except Exception:
        logger.exception("Unexpected race results loading error.")
        st.error("Unable to load race results. Please try again.")
        st.stop()


# Calculate race statistics
stats = get_race_statistics(race_results)

winner = stats["winner"]
fastest_driver = stats["fastest_driver"]
biggest_gainer = stats["biggest_gainer"]
retirements = stats["retirements"]


# Load circuit information
winner_color = get_team_color(winner["constructorName"])

circuit = get_circuit_data(selected_race, season)


# Create header layout
if circuit is not None:

    header_left, header_right = st.columns(
        [1.8, 1],
        gap="large",
        vertical_alignment="center"
    )

else:
    header_left = st.container()


# Race information
with header_left:

    st.markdown(
        f"""
        <div class="race-label">
            ROUND {round_number} / {season}
        </div>

        <div class="race-title">
            {selected_race.upper()}
        </div>

        <div class="race-subtitle">
            {circuit_name} · {country}
        </div>
        """,
        unsafe_allow_html=True
    )


# Circuit visualization
if circuit is not None:

    with header_right:

        circuit_map = create_circuit_map(
            circuit["coordinates"],
            winner_color
        )

        st.plotly_chart(
            circuit_map,
            width="stretch",
            theme=None,
            config={
                "displayModeBar": False,
                "staticPlot": True
            }
        )

        # Circuit technical specifications
        st.html(
            f"""
            <div class="circuit-specs">
                <div class="circuit-stat">
                    <div class="circuit-stat-label">Length</div>
                    <div class="circuit-stat-value">
                        {circuit["length"]:.3f} km
                    </div>
                </div>

                <div class="circuit-stat">
                    <div class="circuit-stat-label">Turns</div>
                    <div class="circuit-stat-value">
                        {circuit["turns"]}
                    </div>
                </div>

                <div class="circuit-stat">
                    <div class="circuit-stat-label">Laps</div>
                    <div class="circuit-stat-value">
                        {circuit["laps"]}
                    </div>
                </div>

                <div class="circuit-stat">
                    <div class="circuit-stat-label">Distance</div>
                    <div class="circuit-stat-value">
                        {circuit["distance"]:.3f} km
                    </div>
                </div>
            </div>
            """
        )


# Create metric cards
col1, col2, col3, col4 = st.columns(4)


# Race winner
with col1:

    render_metric_card(
        "Race Winner",
        winner["familyName"],
        winner["constructorName"],
        winner_color
    )


# Fastest lap
with col2:

    if fastest_driver is not None:

        formatted_time = format_lap_time(
            fastest_driver["fastestLapTime"]
        )

        render_metric_card(
            "Fastest Lap",
            formatted_time,
            fastest_driver["driver"],
            "#BF5AF2"
        )

    else:

        render_metric_card(
            "Fastest Lap",
            "N/A",
            "No data available",
            "#BF5AF2"
        )


# Biggest gainer
with col3:

    if biggest_gainer is not None:

        positions = int(biggest_gainer["positions_gained"])

        render_metric_card(
            "Biggest Gainer",
            f"{positions:+d}",
            biggest_gainer["driver"],
            "#00E676"
        )

    else:

        render_metric_card(
            "Biggest Gainer",
            "N/A",
            "No data available",
            "#00E676"
        )


# Retirements
with col4:

    if retirements == 0:
        retirement_text = "No recorded retirements"

    elif retirements == 1:
        retirement_text = stats["retired_drivers"][0]

    else:
        retirement_text = "Drivers retired"

    render_metric_card(
        "Retirements",
        retirements,
        retirement_text,
        "#FF4545"
    )


# Race performance analysis
left_chart, right_chart = st.columns(2, gap="large")


# Position changes
with left_chart:

    st.markdown(
        '<div class="section-title">Position Changes</div>',
        unsafe_allow_html=True
    )

    st.caption("Net positions gained or lost during the race.")

    position_chart = create_position_change_chart(race_results)

    st.plotly_chart(
        position_chart,
        width="stretch",
        theme=None,
        config={
            "displayModeBar": False
        }
    )


# Constructor performance
with right_chart:

    st.markdown(
        '<div class="section-title">Team Performance</div>',
        unsafe_allow_html=True
    )

    st.caption("Total race points scored by each constructor.")

    team_points = get_team_points(race_results)

    team_chart = create_team_points_chart(team_points)

    st.plotly_chart(
        team_chart,
        width="stretch",
        theme=None,
        config={
            "displayModeBar": False
        }
    )


# Race classification
st.markdown(
    '<div class="section-title">Race Classification</div>',
    unsafe_allow_html=True
)

render_classification(race_results)