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


# lancer vague (equipe, monstre)
# 	Boucle tant que monstre et equipe sont en vie
# 		recuperer liste des membres de l'equipe en vie
# 		equipe attaque monstre
# 			Pour chaque membre de l'equipe en vie
# 				attaque monstre
# 		monstre attaque equipe
# 			selectionner une cible
# 			attaquer cible
# 		afficher les evenements du tour
# 			Afficher Etat des entites
# 				Afficher equipe
# 				Afficher Monstre
# 			Affiche les evenements
# 			Afficher Etat des entites
# 	retourner est equipe en vie ?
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


def lancer_combat_a_mort(db, joueur, equipe):
    monstres = recuperer_monstres_db(db)
    joueur.actual_wave = 1
    while est_equipe_en_vie(equipe):
        monstre = selectionner_monstre_aleatoire(monstres)
        victoire = lancer_vague(joueur, equipe, monstre)
        if victoire:
            joueur.actual_wave += 1
    return joueur.actual_wave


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
