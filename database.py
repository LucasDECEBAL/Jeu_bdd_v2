import os

import pymongo

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGO_DB", "game_db")

# Ouvrir DB
client = pymongo.MongoClient(MONGO_URL)


def connect_db():
    db = client[DB_NAME]
    return db


def close_db():
    client.close()


def recuperer_persos_db(db):
    return list(db["characters"].find())


def recuperer_monstres_db(db):
    return list(db["monsters"].find())

# RECUPERER LES DIFFICULTES
# def recuperer_difficultes_db(db):
    # Lire toutes les difficultes de la collection difficulty

# RECUPERER LES VAGUES
# def recuperer_vagues_db(db):
    # Lire toutes les vagues de la collection vagues
    # Trier les vagues par numero croissant

# RECUPERER LES MONSTRES D'UNE VAGUE
# def recuperer_vague_monsters_db(db, numero_vague):
    # Lire les lignes de vague_monsters de cette vague

# RECUPERER UN EFFET D'OBJET
# def recuperer_effet_db(db, nom_effet):
    # Lire l'effet dont le nom correspond dans item_effects
    # Retourner l'effet trouve ou None

# RECUPERER LES OBJETS
# def recuperer_items_db(db):
    # Lire tous les objets de la collection items

# RECUPERER LES DROPS D'UN MONSTRE
# def recuperer_monster_drops_db(db, nom_monstre):
    # Lire les lignes de monster_drops pour ce monstre

def est_nom_unique(nom, db):
    if db["scores"].find_one({"player_name": nom}):
        return False
    return True


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def get_score_db(db):
    return list(db.scores.find())
