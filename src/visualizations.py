import plotly.graph_objects as go
from src.team_colors import get_team_color
from math import cos, radians

def create_position_change_chart(results):
    """Create an interactive race position change chart."""

    # Filter drivers with valid grid positions
    data = results[results["grid"] > 0].copy()

    # Sort drivers by positions gained
    data = data.sort_values(
        by="positions_gained",
        ascending=True
    )

    # Assign colors according to performance
    colors = []

    for change in data["positions_gained"]:

        if change > 0:
            colors.append("#00E676")

        elif change < 0:
            colors.append("#FF4545")

        else:
            colors.append("#707070")

    # Create the figure
    fig = go.Figure()

    # Add horizontal bars
    fig.add_trace(
        go.Bar(
            x=data["positions_gained"],
            y=data["driverCode"],
            orientation="h",
            marker_color=colors,

            # Text-related arguments
            text=[
                f"{value:+d}" if value != 0 else ""
                for value in data["positions_gained"]
            ],
            textposition="outside",

            # Hover and custom data
            customdata=data[
                ["driver", "constructorName", "grid", "position", "status"]
            ].values,
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Team: %{customdata[1]}<br>"
                "Starting position: %{customdata[2]}<br>"
                "Final position: %{customdata[3]}<br>"
                "Position change: %{x:+d}<br>"
                "Status: %{customdata[4]}"
                "<extra></extra>"
            ),

            # Other display arguments
            cliponaxis=False
        )
    )

    # Mark drivers with no position change
    unchanged = data[data["positions_gained"] == 0]

    fig.add_trace(
        go.Scatter(
            x=unchanged["positions_gained"],
            y=unchanged["driverCode"],
            mode="markers",
            marker=dict(
                color="#A1A1AA",
                size=7
            ),
            text=unchanged["driver"],
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Position change: 0"
                "<extra></extra>"
            )
        )
    )

# Configure chart appearance
    fig.update_layout(
    height=450,
    paper_bgcolor="#000000",
    plot_bgcolor="#000000",
    font=dict(
        color="#FFFFFF",
        family="Arial",
        size=11
    ),
    margin=dict(
        l=55,
        r=40,
        t=10,
        b=35
    ),
    showlegend=False,
    bargap=0.45,
    hoverlabel=dict(
        bgcolor="#151515",
        font_color="#FFFFFF",
        bordercolor="#333333"
    )
)
    
    # Configure horizontal axis
    fig.update_xaxes(
        title="Positions Gained / Lost",
        gridcolor="#1C1C1C",
        zeroline=True,
        zerolinecolor="#555555",
        zerolinewidth=2,
        dtick=1
    )

    # Configure vertical axis
    fig.update_yaxes(
    showgrid=False,
    automargin=True,
    tickfont=dict(size=11),
    categoryorder="array",
    categoryarray=data["driverCode"].tolist()
)
    return fig

def create_team_points_chart(team_points):
    """Create an interactive constructor race points chart."""

    # Sort teams for horizontal display
    data = team_points.sort_values(
        by="points",
        ascending=True
    ).copy()

    # Assign team colors
    colors = []

    for team in data["constructorName"]:
        colors.append(get_team_color(team))

    # Create figure
    fig = go.Figure()

    # Add horizontal bars
    fig.add_trace(
        go.Bar(
            x=data["points"],
            y=data["constructorName"],
            orientation="h",
            marker_color=colors,
            text=[f"{points:g}" for points in data["points"]],
            texttemplate="%{text}",
            textposition="outside",
            cliponaxis=False,
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Race points: %{text}"
                "<extra></extra>"
            )
        )
    )

    # Configure chart appearance
    fig.update_layout(
        height=450,
        paper_bgcolor="#000000",
        plot_bgcolor="#000000",
        font=dict(
            color="#FFFFFF",
            family="Arial",
            size=11
        ),
        margin=dict(
            l=110,
            r=40,
            t=10,
            b=35
        ),
        showlegend=False,
        bargap=0.45,
        hoverlabel=dict(
            bgcolor="#151515",
            font_color="#FFFFFF",
            bordercolor="#333333"
        )
    )

    # Configure horizontal axis
    fig.update_xaxes(
        title="Race Points",
        gridcolor="#1C1C1C",
        zeroline=False,
        rangemode="tozero"
    )

    # Configure vertical axis
    fig.update_yaxes(
        showgrid=False,
        automargin=True, 
        ticksuffix="   "
    )

    return fig

def create_circuit_map(coordinates, team_color):
    """Draw a circuit outline using geographic coordinates."""

    longitude = [point[0] for point in coordinates]
    latitude = [point[1] for point in coordinates]

    # Correct geographic proportions
    mean_latitude = sum(latitude) / len(latitude)

    x = [
        (value - longitude[0]) * cos(radians(mean_latitude))
        for value in longitude
    ]

    y = [
        value - latitude[0]
        for value in latitude
    ]

    fig = go.Figure()

    # Circuit outline
    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines",
            line=dict(
                color=team_color,
                width=4
            ),
            hoverinfo="skip"
        )
    )

    # Configure appearance
    fig.update_layout(
        height=160,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(
            l=12,
            r=12,
            t=16,
            b=12
        ),
        showlegend=False,
        dragmode=False
    )

    fig.update_xaxes(
        visible=False,
        fixedrange=True
    )

    fig.update_yaxes(
        visible=False,
        scaleanchor="x",
        scaleratio=1,
        fixedrange=True
    )

    return fig