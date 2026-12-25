import streamlit as st

from src.data_loader import get_race_results, get_race_schedule


@st.cache_data(
    ttl=21600,
    max_entries=10,
    show_spinner=False
)
def get_cached_schedule(season):
    """Cache race calendars for six hours."""

    return get_race_schedule(season)


@st.cache_data(
    ttl=3600,
    max_entries=150,
    show_spinner=False
)
def get_cached_results(season, round_number):
    """Cache race results for one hour."""

    return get_race_results(season, round_number)