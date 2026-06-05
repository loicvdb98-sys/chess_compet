import os
import time
from models import Tournament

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
#  MENU ROUNDS & MATCHS
# ============================
def menu_rounds(tournament):
    while True:
        clear()
        print_title(f"ROUNDS — {tournament.name}")

        print_menu([
            "Voir les rounds",
            "Voir les matchs d’un round",
            "Encoder un résultat",
            "Retour"
        ])

        choix = input(Color.YELLOW + "\nVotre choix : " + Color.RESET)
        clear()

        # 1) Voir les rounds
        if choix == "1":
            print_title("LISTE DES ROUNDS")
            for r in tournament.rounds:
                status = "✔ Terminé" if r.finished else "⏳ En cours"
                print(f"Round {r.number} — {status}")
            pause(3)

        # 2) Voir les matchs d’un round
        elif choix == "2":
            print_title("CHOIX DU ROUND")
            num = int(input("Numéro du round : "))
            clear()

            round_obj = tournament.rounds[num - 1]

            print_title(f"ROUND {round_obj.number}")
            for m in round_obj.matches:
                print(f"- {m.white.username} vs {m.black.username} — {m.result or 'à jouer'}")
            pause(3)

        # 3) Encoder un résultat
        elif choix == "3":
            print_title("ENCODER UN RÉSULTAT")

            num = int(input("Round : "))
            round_obj = tournament.rounds[num - 1]

            clear()
            print_title(f"ROUND {round_obj.number}")

            for i, m in enumerate(round_obj.matches, 1):
                print(f"{i}. {m.white.username} vs {m.black.username} — {m.result or 'à jouer'}")

            idx = int(input("\nNuméro du match : ")) - 1
            match = round_obj.matches[idx]

            clear()
            print_title("RÉSULTAT")
            print("1 = Victoire Blanc")
            print("2 = Victoire Noir")
            print("3 = Nul")

            res = input("\nChoix : ")

            if res == "1":
                match.result = "1-0"
            elif res == "2":
                match.result = "0-1"
            elif res == "3":
                match.result = "0.5-0.5"

            # Vérifier si tous les matchs sont joués
            if all(m.result is not None for m in round_obj.matches):
                round_obj.finished = True

            print(Color.GREEN + "\n✔ Résultat enregistré !" + Color.RESET)
            pause(2)

        # 4) Retour
        elif choix == "4":
            break

        else:
            print(Color.RED + "❌ Choix invalide." + Color.RESET)
            pause(1)
