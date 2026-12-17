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
