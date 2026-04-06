class Athlete:
    def __init__(self, name, sport):
        self.name = name
        self.sport = sport
        self.medals = []

    def add_medal(self, medal):
        self.medals.append(medal)

    def total_medals(self):
        return len(self.medals)

def sport_demo():
    a1 = Athlete("Ali", "Box")
    a1.add_medal("Gold")
    a1.add_medal("Silver")
    print(a1.name, a1.total_medals())

sport_demo()
