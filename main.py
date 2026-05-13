class Game:
    company = "Ubisoft"

    def __init__(self, name, level, coins, health):
        self.name = name
        self.level = level
        self.coins = coins
        self.health = health

    def show_game(self):
        print(f"Name: {self.name}")
        print(f"Level: {self.level}")
        print(f"Coins: {self.coins}")
        print(f"Health: {self.health}")

    def level_up(self):
        self.level += 1

    def add_coins(self, coin):
        self.coins += coin


g1 = Game("Free Fire", 5, 100, 80)
g2 = Game("PUBG", 8, 200, 90)

g1.show_game()
g2.show_game()

g1.level_up()
g1.add_coins(50)

g2.level_up()
g2.add_coins(100)

g1.show_game()
g2.show_game()
