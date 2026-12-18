from database import DB_NAME, client, close_db

SOURCE_DB_NAME = "jeu_video"

COLLECTIONS = (
    "characters",
    "difficulty",
    "items",
    "monsters",
    "rarities",
    "saves",
    "scores",
    "vagues",
)

# DIFFICULTES
# Chaque difficulte contient : name, hp_multiplier, attack_multiplier, defense_multiplier
# DIFFICULTIES = []

# VAGUES
# Chaque vague contient : wave_number, name
# WAVES = []

# COMPOSITION DES VAGUES
# Chaque ligne contient : wave_number, monster_name, quantity
# WAVE_MONSTERS = []

# RARETES
# Chaque rarete contient : name, color
# RARITIES = []

# EFFETS D'OBJETS
# Chaque effet contient : name, stat, value
# ITEM_EFFECTS = []

# OBJETS
# Chaque objet contient : name, item_type, rarity, effect_name, consumable
# ITEMS = []

# DROPS DE MONSTRES
# Chaque drop contient : monster_name, item_name, drop_rate
# MONSTER_DROPS = []

def creer_collections(db):
    collections_existantes = set(db.list_collection_names())
    for nom_collection in COLLECTIONS:
        if nom_collection not in collections_existantes:
            db.create_collection(nom_collection)


def convertir_entite(document):
    entite = {
        "name": document["name"],
        "attack": document.get("attack", document.get("atk")),
        "defense": document.get("defense", document.get("def")),
        "hp": document["hp"]
    }
    return entite


def initialiser_collection(db_cible, db_source, nom_collection):
    documents = list(db_source[nom_collection].find())
    for document in documents:
        entite = convertir_entite(document)
        db_cible[nom_collection].update_one(
            {"name": entite["name"]},
            {"$setOnInsert": entite},
            upsert=True,
        )
    return len(documents)

# INSERER DES DOCUMENTS SI ABSENTS
# def inserer_documents(db, nom_collection, documents, cles):
    # Pour chaque document de la liste
        # Construire le filtre de recherche avec les champs indiques dans cles
        # Chercher si un document correspond deja a ce filtre dans la collection
        # Si le document n'existe pas encore
            # Inserer le document dans la collection

# INITIALISER LES DIFFICULTES
# def initialiser_difficultes(db):
    # Parcourir la liste DIFFICULTIES
    # Inserer chaque difficulte si son champ name n'existe pas deja dans difficulty

# INITIALISER LES VAGUES
# def initialiser_vagues(db):
    # Parcourir la liste WAVES
    # Inserer chaque vague si son champ wave_number n'existe pas deja dans vagues

# INITIALISER LES COMPOSITIONS DE VAGUES
# def initialiser_vague_monsters(db):
    # Parcourir la liste WAVE_MONSTERS
    # Inserer chaque ligne si le couple wave_number et monster_name n'existe pas deja dans vague_monsters

# INITIALISER LES RARETES
# def initialiser_rarities(db):
    # Inserer chaque rarete de RARITIES si son nom n'existe pas deja dans rarities

# INITIALISER LES EFFETS D'OBJETS
# def initialiser_item_effects(db):
    # Inserer chaque effet de ITEM_EFFECTS si son nom n'existe pas deja dans item_effects

# INITIALISER LES OBJETS
# def initialiser_items(db):
    # Inserer chaque objet de ITEMS si son nom n'existe pas deja dans items

# INITIALISER LES DROPS DE MONSTRES
# def initialiser_monster_drops(db):
    # Inserer chaque drop de MONSTER_DROPS si le couple monster_name et item_name n'existe pas deja dans monster_drops

# INITIALISER LES DONNEES DE REFERENCE
# def initialiser_donnees(db):
    # Initialiser les difficultes dans game_db
    # Initialiser les vagues dans game_db
    # Initialiser les compositions de vagues dans game_db
    # Initialiser les raretes dans game_db
    # Initialiser les effets d'objets dans game_db
    # Initialiser les objets dans game_db
    # Initialiser les drops de monstres dans game_db

# INITIALISER LA BASE game_db
# def main():
    # Ouvrir la base cible game_db
    # Ouvrir la base source jeu_video
    # Creer les collections manquantes de game_db
    # Initialiser les donnees de reference de game_db
    # Pour chaque collection characters et monsters
        # Convertir les documents de jeu_video vers game_db
        # Afficher le nombre de documents verifies
    # Afficher la liste des collections presentes dans game_db
    # Fermer la connexion MongoDB

def main():
    db_cible = client[DB_NAME]
    db_source = client[SOURCE_DB_NAME]
    creer_collections(db_cible)
    for nom_collection in ("characters", "monsters"):
        nombre = initialiser_collection(db_cible, db_source, nom_collection)
        print(f"{nom_collection} : {nombre} documents verifies")
    print(f"collections : {', '.join(sorted(db_cible.list_collection_names()))}")
    close_db()


if __name__ == "__main__":
    main()
