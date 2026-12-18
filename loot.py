# VERIFIER SI UN DROP EST REUSSI
# def est_drop_reussi(drop):
    # Convertir le taux de drop en pourcentage entre 0 et 100
    # Tirer un nombre aleatoire entre 1 et 100
    # Retourner vrai si le tirage est inferieur ou egal au pourcentage

# TROUVER UN OBJET PAR SON NOM
# def trouver_objet(items, nom_objet):
    # Parcourir les objets
        # Si le nom de l'objet correspond
            # Retourner l'objet
    # Retourner None

# TIRER LES DROPS D'UN MONSTRE
# def tirer_drops_monstre(db, nom_monstre):
    # Recuperer les lignes de drops du monstre
    # Recuperer tous les objets de la base
    # Creer une liste vide d'objets gagnes
    # Pour chaque ligne de drop
        # Si le drop est reussi
            # Trouver l'objet correspondant au nom
            # Si l'objet existe
                # Ajouter une copie de l'objet a la liste
    # Retourner la liste des objets gagnes

# ATTRIBUER LE BUTIN D'UNE VAGUE
# def attribuer_butin_vague(db, joueur, monstres):
    # Creer une liste vide d'objets gagnes
    # Pour chaque monstre de la vague
        # Tirer les drops du monstre
        # Pour chaque objet trouve
            # Ajouter l'objet a l'inventaire du joueur
            # Ajouter l'objet a la liste des objets gagnes
    # Retourner la liste des objets gagnes