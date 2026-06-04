from datetime import date
from .gender import Gender

class Player:
    def __init__(self, username, email, birthdate, gender: Gender, elo=None):
        self.username = username
        self.email = email
        self.birthdate = birthdate  # format YYYY-MM-DD
        self.gender = gender
        self.elo = elo if elo is not None else 1200  # règle métier

    @property
    def age(self):
        today = date.today()
        y, m, d = map(int, self.birthdate.split("-"))
        born = date(y, m, d)
        return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

    def __str__(self):
        return f"{self.username} ({self.elo} ELO, {self.gender.value}, {self.age} ans)"
