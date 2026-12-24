TEAM_COLORS = {
    "Ferrari": "#FF2800",
    "McLaren": "#FF8000",
    "Red Bull": "#3671C6",
    "Mercedes": "#00D2BE",
    "Aston Martin": "#229971",
    "Williams": "#64C4FF",
    "Alpine F1 Team": "#FF87BC",
    "Haas F1 Team": "#B6BABD",
    "RB F1 Team": "#6692FF",
    "AlphaTauri": "#6692FF",
    "Alfa Romeo": "#C92D4B",
    "Sauber": "#52E252",
    "Audi": "#F50537",
    "Cadillac F1 Team": "#C0C0C0",
    "Racing Bulls": "#6692FF"
}


def get_team_color(team):
    """Return the display color associated with a team."""

    return TEAM_COLORS.get(team, "#FFFFFF")