import os

from time import sleep

from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from rich.align import Align


MENU = [
    "Lancer Jeu",
    "Afficher LeaderBoard",
    "Quitter"
]

console = Console()


def clear_console():
    # 'nt' correspond à Windows, 'posix' correspond à Linux et macOS
    os.system('cls' if os.name == 'nt' else 'clear')


# BOUCLE INFINI
# 	Faire choisir utilisateur
# 		recuperer un choix valide (message, options, erreur)
# 			tant que INFINI
# 				Afficher les options
# 				demander un choix
# 				si choix est valid
# 					renvoyer le choix
# 				erreur()
# 			Validite:
# 				verifier que le choix est un entier
# 				verifier que le choix est dans un interval


def error_message_choice():
    print("Choix invalide, veuillez choisir une option valide")


def create_menu_message():
    message = "Entrez votre choix: "
    return message


def get_valid_choice(message, options, error_message):
    clear_console()
    from InquirerPy import inquirer
    choice = inquirer.select(
        message=message,
        choices=options,
    ).execute()
    return options.index(choice) + 1

# CHOISIR UNE DIFFICULTE
# def get_difficulty_choice(difficultes):
    # Construire la liste des noms des difficultes
    # Demander un choix valide parmi ces noms
    # Retourner la difficulte choisie

def is_valid(choice, options):

    if not choice.isdigit():
        return False

    choice = int(choice)

    if choice < 1 or choice > len(options):
        return False

    return True

# CHOISIR UN OBJET DANS L'INVENTAIRE
# def get_inventory_choice(inventaire):
    # Construire la liste des options avec le nom et la rarete des objets
    # Ajouter l'option "Retour"
    # Demander un choix valide parmi ces options
    # Si l'option "Retour" est choisie
        # Retourner None
    # Retourner l'objet correspondant au choix

# CHOISIR UN PERSONNAGE DE L'EQUIPE
# def get_team_member_choice(equipe):
    # Construire la liste des options avec le nom et les statistiques des membres
    # Demander un choix valide parmi ces options
    # Retourner le membre correspondant au choix

# AFFICHER LE BUTIN
# def afficher_butin(objets):
    # Si la liste des objets est vide
        # Afficher "Aucun objet trouve"
        # Sortir
    # Afficher "Butin :"
    # Pour chaque objet
        # Afficher le nom et la rarete de l'objet

def get_menu_choice():
    message = create_menu_message()
    choice = get_valid_choice(message, MENU, error_message_choice)
    return choice


def replay():
    choice = get_valid_choice(
        "Voulez-vous rejouer ?\n1. Oui\n2. Non\nEntrez votre choix: ",
        ["1. Oui", "2. Non"], error_message_choice)
    return choice == 1


def creer_titre_tour(player):
    Title = f"Tour de {player.name} - Vague {player.actual_wave}"
    en_tete = Panel(
        Align.center(Title, style=f"bold blue"),
        border_style="blue"
    )
    return en_tete


def creer_text_equipe(equipe):
    return "\n".join([f"{membre['name']} - HP: {membre['hp']}" for membre in equipe])


def creer_team_panel(equipe):
    text_equipe = creer_text_equipe(equipe)
    col_team = Panel(text_equipe, title="🟢 Equipe",
                     border_style="green", expand=True)
    return col_team


def creer_text_monstre(monstre):
    return f"{monstre['name']} - HP: {monstre['hp']}"


def creer_monstre_panel(monstre):
    text_monstre = creer_text_monstre(monstre)
    col_monstre = Panel(text_monstre, title="🔴 Monstre",
                        border_style="red", expand=True)
    return col_monstre


def creer_infos_panel(evenement):
    message = evenement["message"]
    panel = Panel(message, title="Infos", border_style="yellow", expand=True)
    return panel


def afficher_evenements(player, evenements):
    titre_tour = creer_titre_tour(player)
    for evenement in evenements:
        clear_console()

        team = creer_team_panel(evenement["team"])
        monster = creer_monstre_panel(evenement["monster"])
        infos = creer_infos_panel(evenement)
        console.print(titre_tour)
        console.print(Columns([team, infos, monster]))

        sleep(2)
