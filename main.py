from ui.menu import main_menu
from ui.menu_players import menu_players
from models import Player

players = []

def main():
    while True:
        choix = main_menu()

        if choix == "1":
            menu_players(players)

        elif choix == "0":
            break

if __name__ == "__main__":
    main()
