import os
import time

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
#  MENU STYLÉ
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
#  BOUCLE PRINCIPALE
# ============================
def main_menu():
    while True:
        clear()
        print_title("CHESS MANAGEMENT SYSTEM")
        print_menu([
            "Gestion des joueurs",
            "Gestion des tournois",
            "Classements",
            "Quitter"
        ])

        choix = input(Color.YELLOW + "\nVotre choix : " + Color.RESET)
        clear()

        if choix == "1":
            print(Color.GREEN + "→ Menu gestion des joueurs (à implémenter)" + Color.RESET)
            pause(1)

        elif choix == "2":
            print(Color.GREEN + "→ Menu gestion des tournois (à implémenter)" + Color.RESET)
            pause(1)

        elif choix == "3":
            print(Color.GREEN + "→ Menu classements (à implémenter)" + Color.RESET)
            pause(1)

        elif choix == "0":
            print(Color.RED + "Fermeture du programme..." + Color.RESET)
            pause(1)
            break

        else:
            print(Color.RED + "❌ Choix invalide" + Color.RESET)
            pause(1)

if __name__ == "__main__":
    main_menu()
