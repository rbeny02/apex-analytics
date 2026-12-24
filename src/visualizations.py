import plotly.graph_objects as go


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
            text=[
                f"{value:+d}" if value != 0 else "0"
                for value in data["positions_gained"]
            ],
            textposition="outside",
            cliponaxis=False,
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
            )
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