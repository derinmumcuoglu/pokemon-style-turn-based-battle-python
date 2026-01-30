import random

player_pokes = []
enemy_pokes = []

class Pokemon_Attributes:
    def __init__(self, name, type, attack, defense, moves, hp = 100):
        self.name = name
        self.type = type
        self.attack = attack
        self.defense = defense
        self.moves = moves
        self.hp = hp
    
    def is_alive(self):
        return self.hp > 0


def damage_calculator(attacker, defender, move):
    damage = attacker.attack * attacker.move // defender.defense
    return damage

pokemons = [
    Pokemon_Attributes("Charmander", "Fire", 20, 15, {"Scratch": 8, "Ember": 12}),
    Pokemon_Attributes("Bulbasaur", "Grass", 15, 20, {"Tackle": 10, "Vine Whip": 10}),
    Pokemon_Attributes("Squirtle", "Water", 18, 17, {"Bubble": "Bubble", "Water Gun": 15})
]

def choose_pokemon():
    print("Choose your pokemon!")
    for i,x in enumerate(pokemons):
        print(f"{i}. {pokemons[i].name}")
    while True:
        try:
            a = int(input(">"))
            if a in range(0,3):
                player_pokes.append(pokemons[a])
                break
            else:
                print("\x1b[A\x1b[2K\x1b[A")
        except:
            print("\x1b[A\x1b[2K\x1b[A")
    print("You chosed:",pokemons[a].name)
    
choose_pokemon()

def enemy_chooses_pokemon():
    x = random.randint(0, len(pokemons)-1)
    enemy_pokes.append(pokemons[x])

enemy_chooses_pokemon()
