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
    print(Color.CYAN + "╔" + "═" * 60 + "╗")
    print("║" + text.center(60) + "║")
    print("╚" + "═" * 60 + "╝" + Color.RESET)

def print_menu(options):
    print(Color.MAGENTA + "╔" + "═" * 60 + "╗")
    for i, opt in enumerate(options, 1):
        print(f"║  {i}. {opt.ljust(55)}║")
    print("╚" + "═" * 60 + "╝" + Color.RESET)

# ============================
#  MENU CLASSEMENTS
# ============================
def menu_rankings(players_list):
    while True:
        clear()
        print_title("CLASSEMENTS DES JOUEURS")
        print_menu([
            "Classement par ELO",
            "Classement par âge",
            "Classement par genre",
            "Retour au menu principal"
        ])

        choix = input(Color.YELLOW + "\nVotre choix : " + Color.RESET)
        clear()

        # 1) Classement par ELO
        if choix == "1":
            print_title("CLASSEMENT PAR ELO")

            if not players_list:
                print(Color.RED + "Aucun joueur enregistré." + Color.RESET)
            else:
                sorted_players = sorted(players_list, key=lambda p: p.elo, reverse=True)
                for i, p in enumerate(sorted_players, 1):
                    print(Color.GREEN + f"{i}. {p.username} — {p.elo} ELO" + Color.RESET)

            pause(2)

        # 2) Classement par âge
        elif choix == "2":
            print_title("CLASSEMENT PAR ÂGE")

            if not players_list:
                print(Color.RED + "Aucun joueur enregistré." + Color.RESET)
            else:
                sorted_players = sorted(players_list, key=lambda p: p.age, reverse=True)
                for i, p in enumerate(sorted_players, 1):
                    print(Color.GREEN + f"{i}. {p.username} — {p.age} ans" + Color.RESET)

            pause(2)

        # 3) Classement par genre
        elif choix == "3":
            print_title("CLASSEMENT PAR GENRE")

            if not players_list:
                print(Color.RED + "Aucun joueur enregistré." + Color.RESET)
            else:
                males = [p for p in players_list if p.gender == Gender.MALE]
                females = [p for p in players_list if p.gender == Gender.FEMALE]
                others = [p for p in players_list if p.gender == Gender.OTHER]

                print(Color.BLUE + "\nHOMMES :" + Color.RESET)
                for p in males:
                    print(f"- {p.username} ({p.elo} ELO)")

                print(Color.MAGENTA + "\nFEMMES :" + Color.RESET)
                for p in females:
                    print(f"- {p.username} ({p.elo} ELO)")

                print(Color.YELLOW + "\nAUTRES :" + Color.RESET)
                for p in others:
                    print(f"- {p.username} ({p.elo} ELO)")

            pause(3)

        # 4) Retour
        elif choix == "4":
            print(Color.RED + "Retour au menu principal..." + Color.RESET)
            pause(1)
            break

        else:
            print(Color.RED + "❌ Choix invalide." + Color.RESET)
            pause(1)
