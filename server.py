from fastapi import FastAPI
from pymongo import MongoClient
from bson.objectid import ObjectId

app = FastAPI()

# connexion MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["gamesDB"]
collection = db["games"]

# -----------------------------
# CREATE
# -----------------------------

@app.post("/items")
def create_game(game: dict):

    result = collection.insert_one(game)

    return {
        "message": "Game created",
        "id": str(result.inserted_id)
    }

# -----------------------------
# READ ONE
# -----------------------------

@app.get("/items/{item_id}")
def get_game(item_id: str):

    game = collection.find_one({"_id": ObjectId(item_id)})

    if game:
        game["_id"] = str(game["_id"])

    return game

# -----------------------------
# READ ALL
# -----------------------------

@app.get("/items")
def list_games():

    games = []

    for game in collection.find():
        game["_id"] = str(game["_id"])
        games.append(game)

    return games

# -----------------------------
# SEARCH
# -----------------------------

@app.get("/search")
def search_games(keyword: str, genre: str = None, difficulte: int = None):

    query = {
        "$or": [
            {"nom": {"$regex": keyword, "$options": "i"}},
            {"description": {"$regex": keyword, "$options": "i"}}
        ]
    }

    # filtre genre
    if genre:
        query["genre"] = genre

    # filtre difficulté
    if difficulte:
        query["difficulte"] = {"$lte": difficulte}

    results = []

    for game in collection.find(query):
        game["_id"] = str(game["_id"])
        results.append(game)

    return results