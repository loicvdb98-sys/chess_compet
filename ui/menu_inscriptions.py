import os
import time
from models import Tournament, Player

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
#  MENU INSCRIPTIONS
# ============================
def menu_inscriptions(players_list, tournaments_list):
    while True:
        clear()
        print_title("INSCRIPTIONS AUX TOURNOIS")
        print_menu([
            "Inscrire un joueur",
            "Voir les joueurs inscrits",
            "Retour au menu principal"
        ])

        choix = input(Color.YELLOW + "\nVotre choix : " + Color.RESET)
        clear()

        # 1) Inscrire un joueur
        if choix == "1":
            print_title("INSCRIPTION D'UN JOUEUR")

            # Choisir joueur
            print(Color.BLUE + "Liste des joueurs :" + Color.RESET)
            for i, p in enumerate(players_list, 1):
                print(f"{i}. {p.username} ({p.elo} ELO)")

            idx_player = int(input("\nNuméro du joueur : ")) - 1
            player = players_list[idx_player]

            clear()

            # Choisir tournoi
            print_title("CHOIX DU TOURNOI")
            for i, t in enumerate(tournaments_list, 1):
                print(f"{i}. {t.name} — {t.status.value}")

            idx_tournoi = int(input("\nNuméro du tournoi : ")) - 1
            tournoi = tournaments_list[idx_tournoi]

            # Tentative d'inscription
            ok, msg = tournoi.register_player(player)

            if ok:
                print(Color.GREEN + f"\n✔ {player.username} inscrit au tournoi {tournoi.name} !" + Color.RESET)
            else:
                print(Color.RED + f"\n❌ Inscription impossible : {msg}" + Color.RESET)

            pause(2)

        # 2) Voir les joueurs inscrits
        elif choix == "2":
            print_title("JOUEURS INSCRITS")

            for t in tournaments_list:
                print(Color.CYAN + f"\nTournoi : {t.name}" + Color.RESET)
                if not t.players:
                    print(Color.RED + "Aucun joueur inscrit." + Color.RESET)
                else:
                    for p in t.players:
                        print(Color.GREEN + f"- {p.username} ({p.elo} ELO)" + Color.RESET)

            pause(3)

        # 3) Retour
        elif choix == "3":
            print(Color.RED + "Retour au menu principal..." + Color.RESET)
            pause(1)
            break

        else:
            print(Color.RED + "❌ Choix invalide." + Color.RESET)
            pause(1)
