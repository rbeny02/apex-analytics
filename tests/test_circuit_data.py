import json
from src.circuit_data import DATA_DIR, get_circuit_data


def test_catalog():
    catalog = json.loads((DATA_DIR / "circuits.json").read_text(encoding="utf-8"))
    assert [len(catalog[str(y)]) for y in range(2022, 2027)] == [22,22,24,24,23]
    for year, races in catalog.items():
        for name in races:
            event = get_circuit_data(name, year)
            assert event and len(event["coordinates"]) > 10
            assert all(len(point) == 2 for point in event["coordinates"])
            assert abs(event["length"] * event["laps"] - event["distance"]) < 1


def test_spanish_tracks():
    assert get_circuit_data("Spanish Grand Prix", 2025)["file"] == "es-1991"
    assert get_circuit_data("Spanish Grand Prix", 2026)["file"] == "es-2026"
    assert get_circuit_data("Barcelona Grand Prix", 2026)["file"] == "es-1991"
    assert get_circuit_data("Unknown", 2026) is None
