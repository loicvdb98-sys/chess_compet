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
#  MENU GESTION DES TOURNOIS
# ============================
def menu_tournaments(tournaments_list):
    while True:
        clear()
        print_title("GESTION DES TOURNOIS")
        print_menu([
            "Créer un tournoi",
            "Afficher les tournois",
            "Rechercher un tournoi",
            "Supprimer un tournoi",
            "Retour au menu principal"
        ])

        choix = input(Color.YELLOW + "\nVotre choix : " + Color.RESET)
        clear()

        # 1) Créer un tournoi
        if choix == "1":
            print_title("CRÉATION D'UN TOURNOI")

            name = input("Nom du tournoi : ")
            location = input("Lieu : ")
            min_players = input("Min joueurs : ")
            max_players = input("Max joueurs : ")
            elo_min = input("ELO min : ")
            elo_max = input("ELO max : ")

            new_tournament = {
                "name": name,
                "location": location,
                "min_players": min_players,
                "max_players": max_players,
                "elo_min": elo_min,
                "elo_max": elo_max
            }

            tournaments_list.append(new_tournament)

            print(Color.GREEN + "\n✔ Tournoi créé avec succès !" + Color.RESET)
            pause(1)

        # 2) Afficher les tournois
        elif choix == "2":
            print_title("LISTE DES TOURNOIS")
            if not tournaments_list:
                print(Color.RED + "Aucun tournoi enregistré." + Color.RESET)
            else:
                for t in tournaments_list:
                    print(Color.GREEN + f"- {t['name']} ({t['location']})" + Color.RESET)
            pause(2)

        # 3) Rechercher un tournoi
        elif choix == "3":
            print_title("RECHERCHE D'UN TOURNOI")
            search = input("Nom du tournoi : ").lower()

            found = [t for t in tournaments_list if t["name"].lower() == search]

            if found:
                t = found[0]
                print(Color.GREEN + f"✔ Tournoi trouvé : {t['name']} ({t['location']})" + Color.RESET)
            else:
                print(Color.RED + "❌ Aucun tournoi trouvé." + Color.RESET)

            pause(2)

        # 4) Supprimer un tournoi
        elif choix == "4":
            print_title("SUPPRESSION D'UN TOURNOI")
            name = input("Nom du tournoi à supprimer : ").lower()

            found = [t for t in tournaments_list if t["name"].lower() == name]

            if not found:
                print(Color.RED + "❌ Aucun tournoi trouvé." + Color.RESET)
            else:
                tournaments_list.remove(found[0])
                print(Color.GREEN + "✔ Tournoi supprimé !" + Color.RESET)

            pause(2)

        # 5) Retour
        elif choix == "5":
            print(Color.RED + "Retour au menu principal..." + Color.RESET)
            pause(1)
            break

        else:
            print(Color.RED + "❌ Choix invalide." + Color.RESET)
            pause(1)
