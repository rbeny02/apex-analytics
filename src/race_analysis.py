RETIREMENT_STATUSES = {
    "Retired",
    "Accident",
    "Collision",
    "Collision damage",
    "Engine",
    "Power Unit",
    "Power loss",
    "Undertray",
    "Gearbox",
    "Transmission",
    "Hydraulics",
    "Electrical",
    "Mechanical",
    "Brakes",
    "Suspension",
    "Radiator",
    "Overheating",
    "Oil leak",
    "Water leak",
    "Fuel system",
    "Fuel pressure",
    "Turbo",
    "Exhaust",
    "Wheel",
    "Tyre",
    "Puncture",
    "Spun off",
    "Damage",
    "Driveshaft",
    "Clutch",
    "Steering",
    "Fire"
}


def get_race_statistics(results):
    """Calculate key performance indicators for a race."""

    # Race winner
    winner = results.loc[results["position"] == 1].iloc[0]

    # Fastest lap
    valid_laps = results.dropna(subset=["fastestLapTime"])

    fastest_driver = None

    if not valid_laps.empty:
        fastest_driver = valid_laps.loc[
            valid_laps["fastestLapTime"].idxmin()
        ]

    # Biggest position gain
    valid_grid = results[results["grid"] > 0]

    biggest_gainer = None

    if not valid_grid.empty:
        biggest_gainer = valid_grid.loc[
            valid_grid["positions_gained"].idxmax()
        ]

    # Identify race retirements
    retirements = results[
        results["status"].isin(RETIREMENT_STATUSES)
    ]

    return {
        "winner": winner,
        "fastest_driver": fastest_driver,
        "biggest_gainer": biggest_gainer,
        "retirements": len(retirements),
        "retired_drivers": retirements["driver"].tolist()
    }

def get_team_points(results):
    """Calculate total race points scored by each constructor."""

    team_points = (
        results.groupby("constructorName", as_index=False)["points"]
        .sum()
        .sort_values(by="points", ascending=False)
        .reset_index(drop=True)
    )

    return team_points