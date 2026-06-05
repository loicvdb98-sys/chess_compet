class Match:
    def __init__(self, white, black):
        self.white = white
        self.black = black
        self.result = None  # "1-0", "0-1", "0.5-0.5"

    def __str__(self):
        return f"{self.white.username} vs {self.black.username} — {self.result or 'à jouer'}"


class Round:
    def __init__(self, number, matches):
        self.number = number
        self.matches = matches
        self.finished = False

    def __str__(self):
        return f"Round {self.number} ({'Terminé' if self.finished else 'En cours'})"


class RoundRobinGenerator:
    @staticmethod
    def generate(players):
        players = players.copy()

        # Si nombre impair → ajouter un joueur "BYE"
        if len(players) % 2 != 0:
            players.append(None)

        n = len(players)
        rounds = []
        half = n // 2

        for r in range(n - 1):
            matches = []

            for i in range(half):
                p1 = players[i]
                p2 = players[n - 1 - i]

                if p1 is not None and p2 is not None:
                    matches.append(Match(p1, p2))

            rounds.append(Round(r + 1, matches))

            # Rotation des joueurs (Round Robin classique)
            players = [players[0]] + [players[-1]] + players[1:-1]

        return rounds
