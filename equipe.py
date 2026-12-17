from constantes import TEAM_SIZE
from database import recuperer_persos_db
from menu import error_message_choice, get_valid_choice


def est_equipe_complete(equipe):
    return len(equipe) >= TEAM_SIZE


def creer_liste_persos_dispo(persos_db, equipe):
    persos_dispo = persos_db.copy()
    for perso in equipe:
        if perso in persos_dispo:
            persos_dispo.remove(perso)
    return persos_dispo


def create_perso_message(perso):
    return f"{perso['name']} - ATK : {perso['attack']} - HP : {perso['hp']} - DEF : {perso['defense']}"


def create_persos_message(persos):
    message = "Choisissez un perso parmi les suivants:"
    return message


def afficher_equipe(equipe):
    for i in range(TEAM_SIZE):
        if i < len(equipe):
            print(f"{i + 1}. {create_perso_message(equipe[i])}")
        else:
            print(f"{i + 1}. [Vide]")


def get_perso_choice(persos):
    message = create_persos_message(persos)
    persos_choice = [create_perso_message(perso) for perso in persos]
    choice = get_valid_choice(message, persos_choice, error_message_choice)
    return choice


# 				Creer une equipe
# 					recuperer perso depuis la DB
# 					Boucle tant que l'equipe n'est pas complete
# 						Afficher equipe
# 						creer la liste des persos dispo (persos, team)
# 						recuperer un choix valide (persos dispos)
# 						Ajouter le perso choisi a l'equipe
def creer_equipe(db):
    persos_db = recuperer_persos_db(db)
    equipe = []
    while not est_equipe_complete(equipe):
        # afficher_equipe(equipe)
        persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
        choix = get_perso_choice(persos_dispo)
        equipe.append(persos_dispo[choix - 1])
    return equipe
