from pymongo import MongoClient

# connexion MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["ecommerce"]

users = db["users"]
products = db["products"]
orders = db["orders"]

# nettoyage
users.delete_many({})
products.delete_many({})
orders.delete_many({})

# -----------------------
# insertion utilisateurs
# -----------------------

users.insert_many([
    {"nom": "Alice", "age": 25, "ville": "Paris"},
    {"nom": "Bob", "age": 30, "ville": "Lyon"},
    {"nom": "Charlie", "age": 28, "ville": "Paris"}
])

# -----------------------
# insertion produits
# -----------------------

products.insert_many([
    {"nom": "Clavier mécanique", "prix": 120, "categorie": "informatique"},
    {"nom": "Souris gaming", "prix": 60, "categorie": "informatique"},
    {"nom": "Casque audio", "prix": 80, "categorie": "audio"},
    {"nom": "Tapis de souris", "prix": 20, "categorie": "accessoire"},
    {"nom": "Ecran OLED", "prix": 75, "categorie": "informatique"}
])

# -----------------------
# insertion commande
# -----------------------

orders.insert_one({
    "utilisateur": "Alice",
    "produits": ["Clavier mécanique", "Souris gaming"],
    "total": 180
})

# -----------------------
# requêtes
# -----------------------

print("\nTous les utilisateurs :")

for user in users.find():
    print(user)

print("\nProduits avec prix > 50 :")

for product in products.find({"prix": {"$gt": 50}}):
    print(product)

print("\nUtilisateurs à Paris :")

for user in users.find({"ville": "Paris"}):
    print(user)

print("\nCommandes :")

for order in orders.find():
    print(order)

# -----------------------
# mise à jour
# -----------------------

users.update_one(
    {"nom": "Alice"},
    {"$set": {"age": 26}}
)

print("\nAge de Alice modifié")

# -----------------------
# suppression
# -----------------------

products.delete_one({"nom": "Tapis de souris"})

print("\nProduit supprimé")