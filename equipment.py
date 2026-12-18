# AJOUTER UN OBJET A L'INVENTAIRE
# def ajouter_objet_inventaire(joueur, item):
    # Ajouter une copie de l'objet a la liste inventory du joueur

# RETIRER UN OBJET DE L'INVENTAIRE
# def retirer_objet_inventaire(joueur, item):
    # Si l'objet est dans l'inventaire du joueur
        # Retirer l'objet de la liste inventory

# APPLIQUER UN EFFET A UN PERSONNAGE
# def appliquer_effet(membre, effet):
    # Ajouter la valeur de l'effet a la statistique correspondante du membre
    # Retourner le membre modifie

# EQUIPER UN OBJET
# def equiper_objet(membre, item, effet):
    # Appliquer l'effet de l'objet au membre
    # Ajouter une liste equipment au membre si elle n'existe pas
    # Ajouter l'objet a la liste equipment du membre
    # Retourner le membre modifie

# EQUIPER UN OBJET DEPUIS L'INVENTAIRE
# def equiper_depuis_inventaire(db, joueur, equipe, item):
    # Recuperer l'effet de l'objet dans la base
    # Si l'effet est introuvable
        # Afficher un message d'erreur
        # Retourner
    # Demander le personnage de l'equipe a equiper
    # Equiper l'objet sur le personnage choisi
    # Retirer l'objet de l'inventaire du joueur
    # Afficher un message de confirmation

# GERER L'EQUIPEMENT APRES UNE VAGUE
# def gerer_equipement(db, joueur, equipe):
    # Repeter tant que l'inventaire du joueur n'est pas vide
        # Demander un objet a equiper dans l'inventaire
        # Si aucun objet n'est choisi
            # Sortir
        # Equiper l'objet choisi depuis l'inventaire