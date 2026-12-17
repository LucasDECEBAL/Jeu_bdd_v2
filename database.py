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


def est_nom_unique(nom, db):
    if db["scores"].find_one({"player_name": nom}):
        return False
    return True


def enregistrer_score(db, score):
    db.scores.insert_one(score)


def get_score_db(db):
    return list(db.scores.find())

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