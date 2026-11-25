
"""A tea shop API."""

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Tea Shop")

PRICES = {
    "chai": 80,
    "coffee": 150,
    "paratha": 120,
}


@app.get("/hello")
def hello():
    """Say that the shop is open."""
    return {"shop": "open", "items": len(PRICES)}

@app.get("/greet")
def greet(name: str = "friend", loud: bool = False):
    """Greet somebody by name."""
    message = f"Welcome, {name}"
    if loud:
        message = message.upper()
    return {"message": message}

@app.get("/price/{item}")
def price(item: str):
    """Return the price of one item, or 404."""
    if item not in PRICES:
        raise HTTPException(status_code=404, detail=f"We do not sell {item}")
    return {"item": item, "price": PRICES[item]}


