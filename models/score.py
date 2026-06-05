class ScoreSystem:
    @staticmethod
    def compute_player_score(player, rounds):
        score = 0

        for r in rounds:
            for m in r.matches:
                if m.result is None:
                    continue

                if m.white == player:
                    if m.result == "1-0":
                        score += 1
                    elif m.result == "0.5-0.5":
                        score += 0.5

                if m.black == player:
                    if m.result == "0-1":
                        score += 1
                    elif m.result == "0.5-0.5":
                        score += 0.5

        return score
