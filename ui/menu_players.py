import os
import time
from models import Player, Gender

# ============================
#  COULEURS ANSI
# ============================
class Color:
    RESET = "\033[0m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    MAGENTA = "\033[95m"
    BLUE = "\033[94m"
    BOLD = "\033[1m"

# ============================
#  OUTILS
# ============================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause(sec=1):
    time.sleep(sec)

# ============================
#  AFFICHAGE
# ============================
def print_title(text):
    print(Color.BLUE + "╔" + "═" * 60 + "╗")
    print("║" + text.center(60) + "║")
    print("╚" + "═" * 60 + "╝" + Color.RESET)

def print_menu(options):
    print(Color.MAGENTA + "╔" + "═" * 60 + "╗")
    for i, opt in enumerate(options, 1):
        print(f"║  {i}. {opt.ljust(55)}║")
    print("╚" + "═" * 60 + "╝" + Color.RESET)

# ============================
#  CHOIX DU GENRE
# ============================
def choisir_genre():
    print(Color.CYAN + "\nSélection du genre :" + Color.RESET)
    for i, g in enumerate(Gender, 1):
        print(f"{i}. {g.value}")

    while True:
        choix = input(Color.YELLOW + "Votre choix : " + Color.RESET)
        if choix.isdigit() and 1 <= int(choix) <= len(Gender):
            return list(Gender)[int(choix) - 1]
        print(Color.RED + "❌ Choix invalide." + Color.RESET)

# ============================
#  MENU GESTION DES JOUEURS
# ============================
def menu_players(players_list):
    while True:
        clear()
        print_title("GESTION DES JOUEURS")
        print_menu([
            "Créer un joueur",
            "Afficher tous les joueurs",
            "Rechercher un joueur",
            "Retour au menu principal"
        ])

        choix = input(Color.YELLOW + "\nVotre choix : " + Color.RESET)
        clear()

        # 1) Créer un joueur
        if choix == "1":
            print_title("CRÉATION D'UN JOUEUR")

            username = input("Nom d'utilisateur : ")
            email = input("Email : ")
            birthdate = input("Date de naissance (YYYY-MM-DD) : ")
            gender = choisir_genre()

            elo_input = input("ELO (laisser vide pour 1200) : ")
            elo = int(elo_input) if elo_input.strip() else None

            new_player = Player(username, email, birthdate, gender, elo)
            players_list.append(new_player)

            print(Color.GREEN + "\n✔ Joueur créé avec succès !" + Color.RESET)
            pause(1)

        # 2) Afficher tous les joueurs
        elif choix == "2":
            print_title("LISTE DES JOUEURS")
            if not players_list:
                print(Color.RED + "Aucun joueur enregistré." + Color.RESET)
            else:
                for p in players_list:
                    print(Color.GREEN + f"- {p}" + Color.RESET)
            pause(2)

        # 3) Rechercher un joueur
        elif choix == "3":
            print_title("RECHERCHE D'UN JOUEUR")
            search = input("Nom d'utilisateur : ").lower()

            found = [p for p in players_list if p.username.lower() == search]

            if found:
                print(Color.GREEN + f"✔ Joueur trouvé : {found[0]}" + Color.RESET)
            else:
                print(Color.RED + "❌ Aucun joueur trouvé." + Color.RESET)

            pause(2)

        # 4) Retour
        elif choix == "4":
            print(Color.RED + "Retour au menu principal..." + Color.RESET)
            pause(1)
            break

        else:
            print(Color.RED + "❌ Choix invalide." + Color.RESET)
            pause(1)
