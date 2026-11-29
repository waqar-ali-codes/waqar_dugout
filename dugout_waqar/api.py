"""The Dugout web API."""

from pathlib import Path
import numpy as np

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from dugout_waqar.points import team_season_points, team_match_points
from dugout_waqar.matches import load_match
from dugout_waqar.tally import player_roles
from dugout_waqar.loader import (
    load_players,
    load_teams_json,
    save_teams_json,
)
from dugout_waqar.models import FantasyTeam
from dugout_waqar.errors import (
    PlayerNotFoundError,
    InvalidTeamError,
)

class TeamIn(BaseModel):
    """The shape of the JSON body that POST /teams expects."""

    team_name: str
    owner: str
    player_ids: list[str] = Field(min_length=11, max_length=11)
    captain: str
    vice_captain: str

PLAYERS_CSV = "data/players.csv"
TEAMS_JSON = "data/teams.json"


def to_python(value):
    """Convert NumPy values into normal Python values for JSON."""
    if isinstance(value, dict):
        return {key: to_python(item) for key, item in value.items()}
    if isinstance(value, list):
        return [to_python(item) for item in value]
    if isinstance(value, np.generic):
        return value.item()
    return value

app = FastAPI(
    title="Dugout API",
    version="2.0",
    description="Browse the PSL player pool.",
)

# Loaded once, when the server starts, not on every request
players = load_players(PLAYERS_CSV)
teams = {}

# Load all match files for the fantasy season
MATCHES_DIR = Path("data/matches")

season = [
    load_match(path)
    for path in sorted(MATCHES_DIR.glob("match_*.json"))
]

# Create a dictionary of player names and their roles
roles = player_roles(players)

try:
    saved_teams = load_teams_json(TEAMS_JSON, players)
    for team in saved_teams:
        team_id = len(teams) + 1
        teams[team_id] = team
except FileNotFoundError:
    pass

@app.get("/health")
def health():
    """Say that the server is up and report loaded data."""
    return {
        "status": "ok",
        "players": len(players),
        "teams": len(teams),
    }

def team_details(team_id, team):
    """Return a team with its id and calculated details."""

    return {
        "team_id": team_id,
        "team_name": team.team_name,
        "owner": team.owner,
        "player_count": len(team.players),
        "players": [player.to_dict() for player in team.players],
        "captain": team.captain.name if team.captain else None,
        "vice_captain": team.vice_captain.name if team.vice_captain else None,
        "total_credits": team.total_credits(),
        "remaining_credits": team.remaining_credits(),
        "count_by_role": team.count_by_role(),
    }

@app.get("/players")
def list_players(role: str | None = None, franchise: str | None = None):
    """Return the player pool, filtered by role and franchise if asked."""
    found = []
    for player in players.values():
        if role and player.role != role.upper():
            continue
        if franchise and player.franchise.lower() != franchise.lower():
            continue
        found.append(player.to_dict())
    return {"count": len(found), "players": found}

@app.get("/players/{player_id}")
def get_player(player_id: str):
    """Return one player by id, or 404 if there is no such player."""
    if player_id not in players:
        raise HTTPException(status_code=404, detail=f"No player with id {player_id}")
    return players[player_id].to_dict()

@app.post("/teams", status_code=201)
def register_team(team_in: TeamIn):
    """Register a new fantasy team."""

    try:
        team = FantasyTeam.from_dict(team_in.model_dump(), players)
    except PlayerNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    try:
        team.validate()
    except InvalidTeamError as error:
        raise HTTPException(
            status_code=400,
            detail={
                "message": str(error),
                "problems": error.problems,
            },
        )

    team_id = max(teams.keys(), default=0) + 1
    teams[team_id] = team

    save_teams_json(TEAMS_JSON, list(teams.values()))

    return team_details(team_id, team)

@app.get("/teams")
def list_teams():
    """Return all registered fantasy teams."""

    return {
        "count": len(teams),
        "teams": [
            team_details(team_id, team)
            for team_id, team in teams.items()
        ],
    }

@app.get("/teams/{team_id}")
def get_team(team_id: int):
    """Return one registered team."""

    if team_id not in teams:
        raise HTTPException(
            status_code=404,
            detail=f"No team with id {team_id}",
        )

    return team_details(team_id, teams[team_id])

@app.get("/teams/{team_id}/credits")
def get_team_credits(team_id: int):
    """Return the credit summary of one fantasy team."""

    if team_id not in teams:
        raise HTTPException(
            status_code=404,
            detail=f"No team with id {team_id}",
        )

    team = teams[team_id]

    return {
        "team_id": team_id,
        "team_name": team.team_name,
        "total_credits": team.total_credits(),
        "remaining_credits": team.remaining_credits(),
    }
    
@app.get("/teams/{team_id}/points")
def get_team_points(team_id: int):
    """Return what a registered team has scored this season."""

    if team_id not in teams:
        raise HTTPException(
            status_code=404,
            detail=f"No team registered with id {team_id}"
        )

    team = teams[team_id]
    scored = team_season_points(team, season, roles)

    # The most recent match, so that whoever reads this can see which pick is
    # carrying the team. The engine is asked once more rather than twice over.
    latest = team_match_points(team, season[-1], roles)["players"] if season else []

    return to_python({
        "team_id": team_id,
        "team_name": team.team_name,
        "owner": team.owner,
        "matches_played": len(season),
        "total_points": scored["total"],
        "per_match": scored["per_match"],
        "players": latest,
    })
    