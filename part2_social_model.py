from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["socialApp"]

users = db["users"]
posts = db["posts"]

# nettoyage
users.delete_many({})
posts.delete_many({})

# -----------------------
# utilisateurs
# -----------------------

users.insert_many([
    {"username": "alice"},
    {"username": "bob"},
    {"username": "charlie"}
])

# -----------------------
# publications
# -----------------------

posts.insert_many([
    {
        "auteur": "alice",
        "contenu": "Bonjour MongoDB",
        "likes": 5,
        "commentaires": [
            {"user": "bob", "texte": "cool"},
            {"user": "charlie", "texte": "bien vu"}
        ]
    },
    {
        "auteur": "bob",
        "contenu": "Je découvre NoSQL",
        "likes": 8,
        "commentaires": [
            {"user": "alice", "texte": "bienvenue"}
        ]
    },
    {
        "auteur": "alice",
        "contenu": "MongoDB est flexible",
        "likes": 12,
        "commentaires": []
    },
    {
        "auteur": "charlie",
        "contenu": "Hello world",
        "likes": 2,
        "commentaires": []
    },
    {
        "auteur": "bob",
        "contenu": "Encore un post",
        "likes": 4,
        "commentaires": []
    }
])

# -----------------------
# requêtes
# -----------------------

print("\nToutes les publications :")

for post in posts.find():
    print(post)

print("\nPublications de alice :")

for post in posts.find({"auteur": "alice"}):
    print(post)

print("\nCommentaires d'une publication :")

post = posts.find_one({"auteur": "alice"})
print(post["commentaires"])

print("\nPublication avec le plus de likes :")

top_post = posts.find().sort("likes", -1).limit(1)

for post in top_post:
    print(post)

print("\nNombre de publications par utilisateur :")

pipeline = [
    {
        "$group": {
            "_id": "$auteur",
            "total": {"$sum": 1}
        }
    }
]

for result in posts.aggregate(pipeline):
    print(result)