from combat import est_equipe_en_vie, lancer_vague, selectionner_monstre_aleatoire
from database import enregistrer_score, recuperer_monstres_db
from equipe import creer_equipe
from joueur import afficher_score, creer_joueur
from leaderboard import afficher_leaderboard_joueur
from menu import replay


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
