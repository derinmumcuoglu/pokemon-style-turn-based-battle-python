import random
import os
import time
import sys


player_pokes = []
enemy_pokes = []
choose_p_iretation = 0
p_poke = ""
e_poke = ""

max_player_poke_health = 100
current_player_poke_health = 100
max_enemy_poke_health = 100
current_enemy_poke_health = 100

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
    def __init__(self, name, type, attack, defense, moves):
        self.name = name
        self.type = type
        self.attack = attack
        self.defense = defense
        self.moves = moves


def delayed_print(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.01)

def show_healths():
    global p_poke
    global e_poke
    global max_player_poke_health 
    global current_player_poke_health
    global max_enemy_poke_health 
    global current_enemy_poke_health


    current_player_poke_health = max(current_player_poke_health, 0)
    current_enemy_poke_health = max(current_enemy_poke_health, 0)

    # display
    bars = 20
    remaining_health_symbol = "█"
    lost_health_symbol = "_"

    # health color update
    if current_player_poke_health <= 0:
        health_color = color_default
    elif current_player_poke_health < 30:
        health_color = color_red
    elif 100 > current_player_poke_health >= 30:
        health_color = color_yellow
    elif current_player_poke_health == max_player_poke_health:
        health_color = color_green

    if current_enemy_poke_health <= 0:
        enemy_health_color = color_default
    elif current_enemy_poke_health < 30:
        enemy_health_color = color_red
    elif 100 > current_enemy_poke_health >= 30:
        enemy_health_color = color_yellow
    elif current_enemy_poke_health == max_enemy_poke_health:
        enemy_health_color = color_green
    
    

    # bar update
    remaining_health_bars = round(current_player_poke_health / max_player_poke_health * bars)
    lost_health_bars = bars - remaining_health_bars
    remaining_enemy_health_bars = round(current_enemy_poke_health / max_enemy_poke_health * bars)
    lost_enemy_health_bars = bars - remaining_enemy_health_bars

    # printing stats
    delayed_print(f"\x1b[s\x1b[{1};{0}H\x1b[K|{p_poke.name} Health: {current_player_poke_health} / {max_player_poke_health}\t"
        f"{health_color}{remaining_health_bars * remaining_health_symbol}"
          f"{lost_health_bars * lost_health_symbol}{color_default}|"
          f"\t|{e_poke.name} Health: {current_enemy_poke_health} / {max_enemy_poke_health}\t"
        f"{enemy_health_color}{remaining_enemy_health_bars * remaining_health_symbol}"
          f"{lost_enemy_health_bars * lost_health_symbol}{color_default}|\x1b[K\x1b[u\n")


def damage_calculator(attacker, defender, move_name):
    damage = attacker.attack * attacker.moves[move_name] // defender.defense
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
            if a in range(0, len(pokemons)):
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
            if a in range(0, len(player_pokes)):
                delayed_print(f"\n{player_pokes[a].name} is now entering the arena!\x1b[u\x1b[J")
                p_poke = player_pokes[a]
                break
            else:
                delayed_print("\x1b[A\x1b[2K\x1b[A")
        except:
            delayed_print("\x1b[A\x1b[2K\x1b[A")

player_deploying_pokemon()


def battle(player, enemy):
    global current_player_poke_health
    global current_enemy_poke_health
    show_healths()

    while current_player_poke_health > 0 and current_enemy_poke_health > 0:

        delayed_print("\nIts Player's turn! Choose a move.")
        player_poke_moves = list(p_poke.moves.keys())
        for i,move in enumerate(player_poke_moves):
            delayed_print(f"\n{i}. {move}")
        while True:
            try:
                a = int(input("\n> "))
                if a in range(0, len(player_poke_moves)):
                    move_name = player_poke_moves[a]
                    delayed_print(f"\n{player.name} used {move_name}")
                    break
                else:
                    delayed_print("\x1b[A\x1b[2K\x1b[A")
            except:
                delayed_print("\x1b[A\x1b[2K\x1b[A")
        
        take_damage = damage_calculator(player, enemy, move_name)
        current_enemy_poke_health -= take_damage
        show_healths()
        # break
    
    delayed_print("")
        

battle(p_poke, e_poke)


