from data import colors
from game_logic import *
from db import *

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import db

app = FastAPI(title="colors_exam")
db.init_db()

VALID_STATUSES = ["in_progress", "won", "lost"]



class GameIn(BaseModel):
    guess : list[str]


@app.post("/games")
def start_game():
    new_id = db.insert_game(generate_secret_code())
    return {"game_id": new_id, "status": "in_progress", "attempts_used": 0}




@app.post("/games/{game_id}/guesses")
def send_guess(game_id:int,guess:GameIn ):
    game = validate_guess(get_game(guess))
    if (game[3] == 10) or (game[4] != "in_progress"):
        return "Game has already ended", 409
    if game is None:
        raise HTTPException(status_code=422)
    return score_guess(game, guess)





@app.get("/games/{game_id}/status")
def get_score(game_id:int):
    game = db.get_game(game_id)
    if game:
        return game
    raise HTTPException(status_code=404)


