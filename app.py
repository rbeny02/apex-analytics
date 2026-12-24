from pathlib import Path
import streamlit as st
from src.components import render_metric_card, render_classification
from src.formatters import format_lap_time
from src.team_colors import get_team_color
from src.data_loader import get_race_results, get_race_schedule
from src.visualizations import (
    create_position_change_chart,
    create_team_points_chart
)
from src.race_analysis import (
    get_race_statistics,
    get_team_points
)

# Page configuration
st.set_page_config(
    page_title="Apex Analytics",
    page_icon="🏁",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Load custom CSS
def load_css():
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

    season = st.selectbox(
        "Season",
        [2026, 2025, 2024, 2023, 2022],
        index=2
    )

    schedule = get_race_schedule(season)

    if schedule.empty:
        st.warning("No race calendar available.")
        st.stop()

    race_names = schedule["raceName"].tolist()

    selected_race = st.selectbox(
        "Grand Prix",
        race_names,
        index=race_names.index("Italian Grand Prix")
        if "Italian Grand Prix" in race_names else 0
    )

    race_info = schedule[
        schedule["raceName"] == selected_race
    ].iloc[0]

    round_number = int(race_info["round"])
    circuit_name = race_info["circuitName"]
    country = race_info["country"]

    st.divider()

    st.caption("APEX ANALYTICS · V0.1")

# Race header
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

# Load race data
with st.spinner("Loading race data..."):
    race_results = get_race_results(season, round_number)





# Calculate race statistics
stats = get_race_statistics(race_results)

winner = stats["winner"]
fastest_driver = stats["fastest_driver"]
biggest_gainer = stats["biggest_gainer"]
retirements = stats["retirements"]

# Create metric cards
col1, col2, col3, col4 = st.columns(4)

# Race winner
with col1:

    winner_color = get_team_color(winner["constructorName"])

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