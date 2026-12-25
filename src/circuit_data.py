"""Look up an event by season and name, then load its local track outline."""

import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def get_circuit_data(race_name, season):
    """Return display data or None when an event has no local map."""
    with (DATA_DIR / "circuits.json").open(encoding="utf-8") as file:
        catalog = json.load(file)

    event = catalog.get(str(season), {}).get(race_name)
    if event is None:
        return None

    path = DATA_DIR / "tracks" / (event["file"] + ".json")
    if not path.is_file():
        return None

    with path.open(encoding="utf-8") as file:
        coordinates = json.load(file)
    return {**event, "coordinates": coordinates}
