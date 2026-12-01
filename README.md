
# Pakistan Fantasy League — Dugout Fantasy Cricket

## Project Description

Pakistan Fantasy League is a Python-based fantasy cricket team management and season analysis project developed as part of the **Advanced Python for AI** course at LiveX Nano Degree.

The project uses PSL player and match data to create and validate fantasy cricket teams, calculate fantasy points, analyse complete season performance, generate player reports and league leaderboards, and provide functionality through a FastAPI REST API.

The project demonstrates Python programming, object-oriented programming, data handling, validation, exception handling, pandas, NumPy, automated testing, report generation, and REST API development.

## Features

### Player and Team Management

- Load 142 players from a CSV file.
- Display players by franchise and role.
- Create and manage fantasy cricket teams.
- Validate team size, budget, franchise limits, and player roles.
- Detect duplicate players.
- Validate captain and vice-captain selection.
- Calculate total and remaining credits.
- Load teams from CSV and JSON files.
- Save registered API teams to JSON.
- Display legal and illegal team results.
- Report rejected teams from CSV and JSON files.
- Rank fantasy teams by credits.

### Fantasy Points System

- Calculate batting points.
- Calculate bowling points.
- Calculate fielding points.
- Apply captain and vice-captain multipliers.
- Calculate player fantasy points.
- Calculate team points across the season.
- Validate calculated points against expected reference values.

### Whole-Season Analysis — Session 11

- Analyse ball-by-ball cricket data.
- Process 34 matches and 7,672 ball records.
- Analyse batting and bowling performances.
- Calculate sixes, dot balls, wickets, and strike rates.
- Compare run rates across powerplay, middle overs, and death overs.
- Analyse venue performance.
- Calculate team-wise total runs.

### Reports and Leaderboard — Session 12

- Generate a season player report.
- Process 127 players in the report.
- Export report results to `report.csv`.
- Compare generated report values with reference data.
- Generate and verify the class leaderboard.
- Compare all seven class owners against the official leaderboard.

### FastAPI REST API

- Provide a REST API using FastAPI.
- Validate API requests using Pydantic.
- Provide a Python API client using Requests.
- Register fantasy teams through the API.
- Persist registered teams across server restarts.
- Retrieve player and team information.
- Retrieve team credits and season fantasy points.
- Handle invalid requests and missing records.

## Project Structure

```text
Pakistan Fantasy League/
│
├── data/
│   ├── players.csv
│   ├── sample_teams.csv
│   ├── my_team.csv
│   ├── bad_teams.csv
│   ├── bad_teams.json
│   ├── good_teams.json
│   ├── my_bad_teams.json
│   ├── class_teams.csv
│   ├── expected_points.csv
│   ├── reference_report.csv
│   ├── leaderboard_after_match12.csv
│   └── matches/
│
├── dugout_waqar/
│   ├── __init__.py
│   ├── api.py
│   ├── errors.py
│   ├── loader.py
│   ├── models.py
│   ├── rules.py
│   ├── points.py
│   ├── season.py
│   ├── report.py
│   └── tally.py
│
├── tests/
│   └── test_team_validation.py
│
├── main.py
├── call_api.py
├── match_report.py
├── check_points.py
├── check_report.py
├── requirements.txt
├── my_bad_teams.md
└── README.md
```

The structure above shows the main project files. Additional supporting files may be present in the repository.

## Requirements

- Python 3.10 or newer
- pip
- Dependencies listed in `requirements.txt`

## Installation

Clone the repository:

```bash
git clone https://github.com/waqar-ali-codes/waqar_dugout.git
```

Open the project directory:

```bash
cd waqar_dugout
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Main Program

Run the fantasy cricket validation and league ranking program:

```bash
python main.py
```

The program displays player statistics, team validation results, rejected CSV and JSON teams, and league rankings.

## Fantasy Team Rules

- Each team must contain exactly 11 players.
- Maximum budget is 100 credits.
- Maximum 7 players can belong to one franchise.
- WK: 1–2 players.
- BAT: 3–5 players.
- AR: 1–3 players.
- BOWL: 3–5 players.
- Duplicate players are not allowed.
- Captain and vice-captain must belong to the team.
- Captain and vice-captain must be different players.

## Custom Illegal Team Tests — Deliverable 2, Part B2

Two custom illegal fantasy teams were created and submitted through the `POST /teams` API endpoint.

### 1. Duplicate Player Test

- Team name: `Duplicate Player Test`
- Violation: The same player appears twice.
- Expected response: HTTP 400.
- Result: PASS.

### 2. Same Captain and Vice-Captain Test

- Team name: `Same Captain Test`
- Violation: Captain and vice-captain are the same player.
- Expected response: HTTP 400.
- Result: PASS.

Test request bodies are stored in:

`data/my_bad_teams.json`

The actual API responses and test results are documented in:

`my_bad_teams.md`

Both tests confirmed that the API correctly rejects illegal fantasy teams.

## Python API Client

The project includes a Requests-based client for communicating with the FastAPI server.

Start the API server first, then run:

```bash
python call_api.py
```

## Whole-Season Analysis — Session 11

Run the complete season analysis:

```bash
python -m dugout_waqar.season
```

The completed analysis processed:

- 7,672 ball records.
- 34 matches.
- 4 grounds.

### Key Season Analysis Results

| Analysis | Result |
|---|---|
| Most sixes | Hassan Nawaz — 28 |
| Most dot balls | Shaheen Shah Afridi — 114 |
| Highest venue runs per match | Rawalpindi Cricket Stadium — 364.2 |
| Highest strike rate (minimum 200 balls) | Hassan Nawaz — 163.52 |
| Most wickets | Shaheen Shah Afridi — 19 |

### Run Rate by Innings Phase

| Phase | Run Rate |
|---|---:|
| Powerplay | 9.14 |
| Middle Overs | 8.36 |
| Death Overs | 10.97 |

The death overs recorded the highest run rate in the analysed dataset.

### Team-Wise Total Runs

| Team | Total Runs |
|---|---:|
| Lahore Qalandars | 2,295 |
| Islamabad United | 2,000 |
| Karachi Kings | 1,931 |
| Quetta Gladiators | 1,907 |
| Multan Sultans | 1,576 |
| Peshawar Zalmi | 1,492 |

These are the recorded outputs from the completed local season analysis.

## Fantasy Points Validation

Run the points validation script:

```bash
python check_points.py
```

### Recorded Validation Results

| Result | Count |
|---|---:|
| Correct | 42 |
| Wrong | 0 |
| Not Written | 0 |
| Total Checks | 42 |

All 42 recorded fantasy points checks passed.

## Player Report and Leaderboard — Session 12

Generate the season player report:

```bash
python -m dugout_waqar.report
```

Recorded output:

```text
Season report: 127 players, saved to report.csv
```

The generated report contains 127 players.

The report was compared with the reference report, and every compared report column matched to one decimal place.

### Official Class Leaderboard

| Position | Owner | Total Points |
|---:|---|---:|
| 1 | Bilal | 2,172.5 |
| 2 | Zainab | 1,845.5 |
| 3 | Usman | 1,524.0 |
| 4 | Hamza | 1,383.5 |
| 5 | Ayesha | 1,359.5 |
| 6 | Hira | 1,102.5 |
| 7 | Fatima | 707.0 |

All seven class owners matched the recorded official leaderboard comparison.

Run the report validation script:

```bash
python check_report.py
```

## FastAPI REST API

Start the API server from the project root directory:

```bash
uvicorn dugout_waqar.api:app --reload
```

The API runs at:

```text
http://127.0.0.1:8000
```

## API Documentation

Open the interactive Swagger documentation in your browser:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API status and data counts |
| GET | `/players` | List all players |
| GET | `/players?role=BAT` | Filter players by role |
| GET | `/players?franchise=Lahore Qalandars` | Filter players by franchise |
| GET | `/players/{player_id}` | Get one player |
| POST | `/teams` | Register a fantasy team |
| GET | `/teams` | List registered teams |
| GET | `/teams/{team_id}` | Get one fantasy team |
| GET | `/teams/{team_id}/credits` | Get team credit summary |
| GET | `/teams/{team_id}/points` | Get team season fantasy points |

## Team Registration

The `POST /teams` endpoint accepts a JSON request containing:

- `team_name`
- `owner`
- `player_ids`
- `captain`
- `vice_captain`

The request must contain exactly 11 player IDs.

Successful team registration returns HTTP 201.

Error responses include:

- HTTP 400: Fantasy team validation failed.
- HTTP 404: Player or team was not found.
- HTTP 422: Request body validation failed.

Registered teams are saved in `data/teams.json` and loaded when the API starts.

The runtime file `data/teams.json` is not included in Git.

## Team Season Points API — Week 3

The project provides an endpoint to retrieve fantasy points for a registered team across the season.

Example request:

```http
GET /teams/1/points
```

Recorded successful response: **HTTP 200**.

The recorded response for team ID 1 included:

| Field | Value |
|---|---|
| Team ID | 1 |
| Team Name | Lahore Qalandar |
| Owner | Waqar |
| Matches Played | 12 |
| Total Points | 1,428.5 |

Per-match points:

```text
[214, 0, 290, 128, 26, 147, 114, 112, 74.5, 79, 187, 57]
```

### Invalid Team ID Test

Example request:

```http
GET /teams/9999/points
```

Recorded result: **HTTP 404**.

Response:

```json
{
  "detail": "No team registered with id 9999"
}
```

This confirms that the API handles an unknown team ID with a not-found response.

## Automated Tests

Run the unit tests using unittest:

```bash
python -m unittest discover -s tests -v
```

Run the tests using pytest:

```bash
python -m pytest -q
```

Recorded local test results:

- unittest: 3 tests passed.
- pytest: 3 tests passed.

The project also includes dedicated fantasy points and report validation scripts.

Run all main verification commands:

```bash
python check_points.py
python check_report.py
pytest -q
```

These results reflect the recorded local project verification. Run the commands again after making code changes.

## Useful Commands Summary

```bash
python main.py
python -m dugout_waqar.season
python -m dugout_waqar.report
python check_points.py
python check_report.py
python -m pytest -q
uvicorn dugout_waqar.api:app --reload
```

## GitHub Repository

The complete project source code is available at:

https://github.com/waqar-ali-codes/waqar_dugout

### Recorded Week 3 Development Commits

| Commit | Description |
|---|---|
| `37840dd` | Complete season report and scoring checks |
| `32c575f` | Add fantasy season points and team API |
| `977a37a` | Add whole season analysis with pandas |
| `23b385b` | Add groupby season statistics |

## Author

**Waqar Ali**

LiveX Nano Degree  
Advanced Python for AI
