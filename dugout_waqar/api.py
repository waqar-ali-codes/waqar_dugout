"""The Dugout web API."""

from fastapi import FastAPI, HTTPException
from dugout_waqar.loader import load_players

PLAYERS_CSV = "data/players.csv"

app = FastAPI(
    title="Dugout API",
    version="2.0",
    description="Browse the PSL player pool.",
)

# Loaded once, when the server starts, not on every request
players = load_players(PLAYERS_CSV)


@app.get("/health")
def health():
    """Say that the server is up. The first thing to check when nothing works."""
    return {"status": "ok", "players": len(players)}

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