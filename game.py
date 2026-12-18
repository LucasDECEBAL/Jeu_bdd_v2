import copy
import random

from database import enregistrer_score, recuperer_monstres_db
from leaderboard import afficher_leaderboard_joueur
from player import afficher_score, creer_joueur
from team import creer_equipe
from ui import afficher_evenements, replay


def copy_entity(entite):
    return copy.deepcopy(entite)


def copy_team(equipe):
    return [copy_entity(membre) for membre in equipe]


def est_entite_en_vie(entite):
    return entite["hp"] > 0


def est_equipe_en_vie(equipe):
    for membre in equipe:
        if est_entite_en_vie(membre):
            return True
    return False


def selectionner_monstre_aleatoire(monstres):
    return random.choice(monstres)


def recuperer_membres_en_vie(equipe):
    membres_en_vie = []
    for membre in equipe:
        if est_entite_en_vie(membre):
            membres_en_vie.append(membre)
    return membres_en_vie


def choose_target_in_team(equipe):
    return random.choice(equipe)


def infliger_degats(atk, defn):
    degats = max(atk["attack"] - defn["defense"], 1)
    defn["hp"] = max(defn["hp"] - degats, 0)
    return f"{atk['name']} inflige {degats} degats a {defn['name']}"

# CALCULER LES DEGATS PROJETES
# def calculer_degats_projetes(attaquant, cible):
    # Soustraire la defense de la cible a l'attaque de l'attaquant
    # Si les degats sont inferieurs a 1
        # Retourner 1
    # Retourner les degats

# CREER L'OPTION DE CIBLE
# def creer_option_cible(attaquant, monstre):
    # Calculer les degats projetes de l'attaquant sur le monstre
    # Construire un texte avec le nom du monstre, ses PV et les degats projetes
    # Retourner ce texte

# CHOISIR UNE CIBLE
# def choisir_cible(attaquant, monstres):
    # Recuperer les monstres encore en vie
    # Construire la liste des options avec creer_option_cible
    # Construire le message de choix avec le nom de l'attaquant
    # Demander un choix valide parmi les options
    # Retourner le monstre correspondant au choix

# ATTAQUER LES MONSTRES AVEC L'EQUIPE
# def equipe_attaque_monstre(membres_en_vie, monstres):
    # Creer une liste vide d'evenements
    # Pour chaque membre de l'equipe en vie
        # Si la vague est encore en vie
            # Choisir une cible parmi les monstres en vie
            # Infliger les degats du membre a la cible
            # Ajouter l'evenement avec l'equipe et le monstre cible copies
    # Retourner la liste d'evenements

def equipe_attaque_monstre(membres_en_vie, monstre):
    evenements = []
    for membre in membres_en_vie:
        if est_entite_en_vie(monstre):
            evenements.append({"message": infliger_degats(membre, monstre),
                               "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
    return evenements


def monstre_attaque_equipe(monstre, equipe):
    evenements = []
    if not est_entite_en_vie(monstre):
        return []
    membres_en_vie = recuperer_membres_en_vie(equipe)
    target = choose_target_in_team(membres_en_vie)
    evenements.append({"message": infliger_degats(monstre, target),
                       "monster": copy_entity(monstre), "team": copy_team(equipe)})
    return evenements

# APPLIQUER LA DIFFICULTE A UN MONSTRE
# def appliquer_difficulte(monstre, difficulte):
    # Copier le monstre
    # Multiplier ses PV par hp_multiplier
    # Multiplier son attaque par attack_multiplier
    # Multiplier sa defense par defense_multiplier
    # Retourner le monstre modifie

# TROUVER UN MONSTRE PAR SON NOM
# def trouver_monstre(monstres, nom_monstre):
    # Parcourir les monstres
        # Si le nom du monstre correspond
            # Retourner le monstre
    # Retourner None

# CHARGER LES MONSTRES D'UNE VAGUE
# def charger_monstres_vague(db, numero_vague, difficulte):
    # Recuperer tous les monstres de la base
    # Recuperer la composition de la vague
    # Creer une liste vide de monstres
    # Pour chaque ligne de composition
        # Trouver le monstre correspondant au nom
        # Repeter quantity fois
            # Ajouter une copie du monstre avec la difficulte
    # Retourner la liste des monstres

# VERIFIER SI LA VAGUE EST EN VIE
# def est_vague_en_vie(monstres):
    # Parcourir les monstres
        # Si un monstre est en vie
            # Retourner True
    # Retourner False

# FAIRE ATTAQUER LES MONSTRES
# def monstres_attaquent_equipe(monstres, equipe):
    # Creer une liste vide d'evenements
    # Pour chaque monstre
        # Si le monstre est en vie et l'equipe est en vie
            # Ajouter les evenements de l'attaque du monstre
    # Retourner la liste d'evenements


# LANCER UNE VAGUE
# def lancer_vague(joueur, equipe, monstres):
    # Repeter tant que l'equipe est en vie et que la vague est en vie
        # Recuperer les membres de l'equipe en vie
        # Faire attaquer chaque membre sur la cible choisie
        # Faire attaquer les monstres en vie sur l'equipe
        # Afficher les evenements du tour
    # Retourner vrai si l'equipe est en vie

def lancer_vague(joueur, equipe, monstre):
    while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
        # TODO: Affichage RICH
        evenements = []

        membres_en_vie = recuperer_membres_en_vie(equipe)

        evenements += equipe_attaque_monstre(membres_en_vie, monstre)
        evenements += monstre_attaque_equipe(monstre, equipe)

        afficher_evenements(joueur, evenements)

        # input("")

    return est_equipe_en_vie(equipe)


# LANCER LE COMBAT A MORT
# def lancer_combat_a_mort(db, joueur, equipe, difficulte):
    # Recuperer les vagues triees par numero
    # Pour chaque vague
        # Mettre a jour le numero de vague actuel
        # Charger les monstres de la vague avec la difficulte
        # Lancer la vague
        # Si l'equipe est morte
            # Afficher la fin de la partie
            # Retourner le numero de vague actuel
    # Afficher la victoire
    # Retourner le nombre de vagues

def lancer_combat_a_mort(db, joueur, equipe):
    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while est_equipe_en_vie(equipe):
        monstre = selectionner_monstre_aleatoire(monstres)
        victoire = lancer_vague(joueur, equipe, monstre)
        if victoire:
            joueur.actual_wave += 1
    return joueur.actual_wave


# CHOISIR UNE DIFFICULTE
# def choisir_difficulte(db):
    # Recuperer les difficultes de la base
    # Demander le choix d'une difficulte
    # Retourner la difficulte choisie

# JOUER LES PARTIES
# def jouer_parties(db, joueur, difficulte):
    # Repeter
        # Creer l'equipe
        # Lancer le combat a mort avec la difficulte
        # Mettre a jour le score du joueur
        # Afficher le score du joueur
        # Afficher le leaderboard avec le joueur
        # Si le joueur ne veut pas rejouer
            # Sortir

# LANCER LE JEU
# def lancer_jeu(db):
    # Demander le nom du joueur
    # Demander la difficulte
    # Jouer les parties
    # Enregistrer le score du joueur

def lancer_jeu(db):
    joueur = creer_joueur(db)

    while True:
        equipe = creer_equipe(db)
        waves = lancer_combat_a_mort(db, joueur, equipe)
        joueur.waves = waves
        afficher_score(joueur)
        afficher_leaderboard_joueur(db, joueur.to_db_score())
        if not replay():
            break
    enregistrer_score(db, joueur.to_db_score())
