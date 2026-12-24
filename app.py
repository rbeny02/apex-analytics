import streamlit as st

from src.data_loader import get_race_results


# Page configuration
st.set_page_config(
    page_title="Apex Analytics",
    page_icon="🏁",
    layout="wide"
)

# Main header
st.title("APEX ANALYTICS")
st.caption("FORMULA 1 PERFORMANCE INTELLIGENCE")

st.divider()

# Race information
st.header("Italian Grand Prix")
st.subheader("Monza | 2024 Season")

# Load race results
with st.spinner("Loading race data..."):
    race_results = get_race_results(2024, 16)

# Display race results
st.subheader("Race Classification")

st.dataframe(
    race_results,
    hide_index=True
)