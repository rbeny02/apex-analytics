# Apex Analytics circuit data

Copy data, src and tests into the project. In app.py use get_circuit_data(selected_race, season). Run python -m pytest tests/test_circuit_data.py.

The season and race name identify an event. Circuit IDs follow https://api.jolpi.ca/ergast/f1/ (2022–2026 snapshot). Entries use scheduled specifications, not actual race distances after stoppages. See each source link. Turn counts are reference values and have not been independently checked for every edition. Sepang uses the F1 circuit guide distance. Las Vegas 2023 uses the FIA final classification.

Outlines are schematic, one per venue, not historical reconstructions. Coordinates extracted from https://github.com/bacinger/f1-circuits (f1-circuits.geojson), longitude and latitude only. See LICENSE.txt. Do not use the outlines to measure lap length or locate sector boundaries.
