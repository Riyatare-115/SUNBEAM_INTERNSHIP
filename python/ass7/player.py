#Q19.Create a class Player with name.Create a class Team that contains multiple players.Add a method to display team members


class Player:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Player Name: {self.name}")


class Team:
    def __init__(self):
        self.players = []

    def add_player(self, p):
        self.players.append(p)

    def display_team(self):
        for p in self.players:
            p.display()


p1 = Player("Riya")
p2 = Player("Priya")
p3 = Player("Sneha")

t = Team()

t.add_player(p1)
t.add_player(p2)
t.add_player(p3)

t.display_team()