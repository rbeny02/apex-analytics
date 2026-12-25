# APEX ANALYTICS

### Formula 1 Performance Intelligence

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

Apex Analytics is an interactive Formula 1 analytics platform built
with Python, designed to explore race results, driver performance
and constructor statistics through interactive data visualizations.

The project combines software engineering, data analysis and my
personal interest in motorsport.

## Dashboard Preview

![Apex Analytics Dashboard](assets/screenshots/dashboard.png)

## Features

- Interactive season and Grand Prix selection.
- Historical race results from 2022 to 2026, subject to availability.
- Dynamic circuit visualization using geographic coordinates.
- Circuit technical specifications.
- Race winner and fastest lap identification.
- Position gain and loss analysis.
- Constructor performance analysis.
- Retirement statistics.
- Interactive race classification.
- Dynamic team colors.
- Data caching and API error handling.

## Performance Analysis

![Performance Analytics](assets/screenshots/analytics.png)

### Driver Position Changes

Compare starting grid positions against final race classifications
to identify the biggest gains and losses.

Position change is calculated using the following formula.

```text
Position Change = Starting Grid Position - Final Position
```

Positive values indicate positions gained, while negative values
indicate positions lost.

This metric represents net position changes and does not measure
the number of overtakes performed during a race.

### Constructor Performance

Aggregate race points by constructor to compare team performance
throughout individual Grand Prix events.

## Race Classification

![Race Classification](assets/screenshots/classification.png)

The classification includes driver names, constructors, starting
positions, championship points, fastest lap times and finishing status.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| FastF1 | Motorsport data access |
| Pandas | Data processing and analysis |
| Plotly | Interactive visualizations |
| Streamlit | Web application framework |
| HTML & CSS | Custom interface design |
| JSON & GeoJSON | Circuit data and geographic coordinates |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Project Structure

```text
apex-analytics/
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── screenshots/
│   └── style.css
├── data/
│   ├── circuits.json
│   └── tracks/
├── src/
│   ├── __init__.py
│   ├── cache.py
│   ├── circuit_data.py
│   ├── components.py
│   ├── data_loader.py
│   ├── formatters.py
│   ├── race_analysis.py
│   ├── team_colors.py
│   └── visualizations.py
├── tests/
│   ├── test_circuit_data.py
│   ├── test_formatters.py
│   └── test_race_analysis.py
├── app.py
├── requirements.txt
├── README.md
└── LICENSE
```

## Installation

The project was developed using Python 3.13.

### 1. Clone the repository

```bash
git clone https://github.com/rbeny02/apex-analytics.git
cd apex-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS and Linux

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will be available at:

http://localhost:8501

An internet connection is required to retrieve race calendars
and results.

## Testing

The project includes automated tests for race statistics,
circuit data and lap time formatting.

Run the test suite with:

```bash
python -m pytest -v
```

## Architecture

The application follows a modular architecture based on
separation of concerns.

| Module | Responsibility |
|---|---|
| data_loader.py | Retrieve and prepare race data |
| race_analysis.py | Calculate performance metrics |
| circuit_data.py | Retrieve local circuit information |
| visualizations.py | Generate interactive charts |
| components.py | Render reusable interface components |
| formatters.py | Format race and lap time data |
| team_colors.py | Manage constructor colors |
| cache.py | Cache API results |
| app.py | Coordinate application functionality |

## Data Sources

- [FastF1](https://github.com/theOehrly/Fast-F1)
- [Jolpica F1 API](https://github.com/jolpica/jolpica-f1)
- [Formula 1 Circuit GeoJSON](https://github.com/bacinger/f1-circuits)
- [Formula 1](https://www.formula1.com/)

Circuit coordinates are derived from the F1 Circuits repository
by Tomislav Bacinger, distributed under the MIT License.

The corresponding license is included in `data/tracks/LICENSE.txt`.

## Current Limitations

- Race results depend on external data availability.
- Retirement detection relies on a predefined collection of statuses.
- Circuit outlines are schematic and may differ from historical layouts.
- Circuit specifications describe scheduled race distances.
- Net position changes exclude invalid starting grid positions.

## Roadmap

- [x] Race overview dashboard
- [x] Interactive race classification
- [x] Constructor performance analysis
- [x] Driver position change analysis
- [x] Circuit visualization
- [x] Automated unit testing
- [x] Data caching
- [ ] Driver comparison
- [ ] Lap time analysis
- [ ] Tyre strategy analysis
- [ ] Pit stop analysis
- [ ] Telemetry visualization
- [ ] Championship standings
- [ ] Continuous integration
- [ ] Public deployment

## Author

**Rania Benyaich**

 Degree in Computer Engineering 

Interested in software engineering, data analytics and motorsport.

[GitHub](https://github.com/rbeny02)

## License

This project is distributed under the MIT License.

Apex Analytics is an independent educational and portfolio project.
It is not affiliated with or endorsed by Formula 1, the FIA or
any Formula 1 team.