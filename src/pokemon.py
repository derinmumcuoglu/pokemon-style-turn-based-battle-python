import random
import os
import time
import sys


player_pokes = []
enemy_pokes = []
choose_p_iretation = 0
p_poke = ""
e_poke = ""


# colors
color_green = "\x1b[92m"
color_yellow = "\x1b[33m"
color_red = "\x1b[91m"
color_blue = "\x1b[34m"
color_orange = "\x1b[38;5;202m"
color_purple = "\x1b[38;5;93m"
color_default = "\x1b[0m"




os.system("cls")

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

def delayed_print(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.03)

def damage_calculator(attacker, defender, move_name):
    damage = attacker.attack * attacker.move[move_name] // defender.defense
    return damage


pokemons = [
    Pokemon_Attributes(f"{color_red}Charmander{color_default}", "Fire", 20, 15, {"Scratch": 8, "Ember": 12}),
    Pokemon_Attributes(f"{color_green}Bulbasaur{color_default}", "Grass", 15, 20, {"Tackle": 10, "Vine Whip": 10}),
    Pokemon_Attributes(f"{color_blue}Squirtle{color_default}", "Water", 18, 17, {"Bubble": "Bubble", "Water Gun": 15})
]

def enemy_chooses_pokemon():
    global e_poke
    for i in range(2):
        x = random.randint(0, len(pokemons)-1)
        enemy_pokes.append(pokemons[x])
    z = random.randint(0, len(enemy_pokes)-1)
    e_poke = enemy_pokes[z]


enemy_chooses_pokemon()


def choose_pokemon():
    global choose_p_iretation
    delayed_print(f"\x1b[s\x1b[{1};{0}HChoose your pokemons!")
    for i,x in enumerate(pokemons):
        delayed_print(f"\n{i}. {pokemons[i].name}")
    while True:
        try:
            a = int(input("\n> "))
            if a in range(0,len(pokemons)):
                delayed_print(f"\nYou chosed: {pokemons[a].name}")
                player_pokes.append(pokemons[a])
                pokemons.pop(a)
                break
            else:
                delayed_print("\x1b[A\x1b[2K\x1b[A")
        except:
            delayed_print("\x1b[A\x1b[2K\x1b[A")
    choose_p_iretation += 1
    
    if choose_p_iretation == 2:
        print("\x1b[u\x1b[J")
        return None
    else:
        delayed_print(f"\nNow choose the other pokemon.\x1b[u\x1b[J")
        choose_pokemon()
    
choose_pokemon()

def player_deploying_pokemon():
    global p_poke
    delayed_print("\x1b[AChoose a pokemon to deploy.")
    for i,x in enumerate(player_pokes):
            delayed_print(f"\n{i}. {player_pokes[i].name}")
    while True:
        try:
            a = int(input("\n> "))
            if a in range(0,len(player_pokes)):
                delayed_print(f"\n{player_pokes[a].name} is now entering the arena!")
                p_poke = player_pokes[a]
                break
            else:
                delayed_print("\x1b[A\x1b[2K\x1b[A")
        except:
            delayed_print("\x1b[A\x1b[2K\x1b[A")

player_deploying_pokemon()



def battle(p1, p2):
    turn = 1
    while p1.is_alive() and p2.is_alive():
        attacker = p1 if turn % 2 == 1 else p2
        defender = p2 if turn % 2 == 1 else p1

        print(f"Its Player's turn! Choose a move.")

        # for i in enumerate(player_pokes)