import random
import os
import time
import sys


player_pokes = []
enemy_pokes = []
choose_p_iretation = 0
p_poke = ""
e_poke = ""
TURN_ENEMY = 0
TURN_PLAYER = 1
current_turn = TURN_PLAYER
skip_turn = None
player_cant_use_bubble_second_time = False
enemy_cant_use_buble_second_time = False

current_player_poke_health = 100
current_enemy_poke_health = 100

# colors
color_green = "\x1b[92m"
color_yellow = "\x1b[33m"
color_red = "\x1b[91m"
color_blue = "\x1b[34m"
color_light_blue = "\x1b[38;5;159m"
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


def delayed_print(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        # time.sleep(0.01)

def show_healths():
    global p_poke
    global e_poke
    global current_player_poke_health
    global current_enemy_poke_health
    max_enemy_poke_health = 100
    max_player_poke_health = 100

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


# def player_switch_poke():
#     pass


def player_special_moves(player_special):
    global skip_turn
    global player_cant_use_bubble_second_time 

    if player_special == "Bubble_attack":
        if not skip_turn == TURN_ENEMY and player_cant_use_bubble_second_time == False:
            delayed_print("\nPlayer's Squirtle used Bubble! Enemy is trapped inside the bubble\n")
            player_cant_use_bubble_second_time = True
            skip_turn = TURN_ENEMY
        elif player_cant_use_bubble_second_time == True:
            delayed_print("\nEnemy is already inside the bubble. Nothing happens.")
            return None

    player_desicion()

def enemy_special_moves(enemy_special):
    global skip_turn
    global enemy_cant_use_buble_second_time

    if enemy_special == "Bubble_attack":
        if not skip_turn == TURN_PLAYER and enemy_cant_use_buble_second_time == False:
            delayed_print("\nIts Enemy's turn!")
            delayed_print("\nEnemy's Squirtle used Bubble! Player is trapped inside the bubble\n")
            enemy_cant_use_buble_second_time = True
            skip_turn = TURN_PLAYER

            
    enemy_desicion()
    



def damage_calculator(attacker, defender, move_name):
    multiplier = 1
    critical = 1
    randomness = random.uniform(0.85,1)
    miss_chance = random.randint(0,9)
    critical_chance = random.randint(0,23)

    if miss_chance == 0:
        delayed_print(f"\n{attacker.name} missed!")
        multiplier *= 0

    if move_name == "\x1b[91mEmber\x1b[0m" and defender.type == "Grass":
        multiplier *= 1.5
    if move_name == "\x1b[92mVine Whip\x1b[0m" and defender.type == "Water":
        multiplier *= 1.5
    if move_name == "\x1b[34mWater Gun\x1b[0m" and defender.type == "Fire":
        multiplier *= 1.5
    
    if move_name == "\x1b[91mEmber\x1b[0m" and defender.type == "Water":
        multiplier *= 0.75
    if move_name == "\x1b[92mVine Whip\x1b[0m" and defender.type == "Fire":
        multiplier *= 0.75
    if move_name == "\x1b[34mWater Gun\x1b[0m" and defender.type == "Grass":
        multiplier *= 0.75

    #STAB
    # if multiplier == 1.5:
    #     if move_name == "\x1b[91mEmber\x1b[0m" and attacker.type == "Fire":
    #         multiplier *= 1.5
    #     if move_name == "\x1b[92mVine Whip\x1b[0m" and attacker.type == "Grass":
    #         multiplier *= 1.5
    #     if move_name == "\x1b[34mWater Gun\x1b[0m" and attacker.type == "Water":
    #         multiplier *= 1.5
    
    if critical_chance == 0:
        critical *= 1.5
        delayed_print(f"\n{color_red}Its a critical hit!{color_default}")

    if multiplier == 0.75:
        delayed_print(f"\n{color_light_blue}Its not very effective.{color_default}")

    if multiplier == 1.5:
        delayed_print(f"\n{color_yellow}Its super effective!{color_default}")

    damage = attacker.attack * attacker.moves[move_name] * multiplier * critical * randomness // defender.defense
    return damage


pokemons = [
    Pokemon_Attributes(f"{color_red}Charmander{color_default}", "Fire", 20, 15, {"Scratch": 15, f"{color_red}Ember{color_default}": 12}),
    Pokemon_Attributes(f"{color_green}Bulbasaur{color_default}", "Grass", 15, 20, {"Tackle": 999, f"{color_green}Vine Whip{color_default}": 999}),
    Pokemon_Attributes(f"{color_blue}Squirtle{color_default}", "Water", 18, 17, {"Bubble": "Bubble_attack", f"{color_blue}Water Gun{color_default}": 11})
]

def enemy_chooses_pokemon():
    global e_poke
    for i in range(2):
        x = random.randint(0, len(pokemons)-1)
        enemy_pokes.append(pokemons[x])
    z = random.randint(0, len(enemy_pokes)-1)
    e_poke = enemy_pokes[z]
    delayed_print(f"\nEnemy's {e_poke.name} is coming for the battle!\x1b[u\x1b[J")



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
    global current_player_poke_health

    delayed_print("\x1b[AChoose a pokemon to deploy.")
    for i,poke in enumerate(player_pokes):
            if poke.hp < 0 or poke == p_poke:
                continue
            delayed_print(f"\n{i}. {player_pokes[i].name} Hp: {player_pokes[i].hp}")
    while True:
        try:
            a = int(input("\n> "))
            if a in range(0, len(player_pokes)):
                delayed_print(f"\n{player_pokes[a].name} is now entering the arena!")
                p_poke = player_pokes[a]
                current_player_poke_health = p_poke.hp
                enemy_chooses_pokemon()
                break
            else:
                delayed_print("\x1b[A\x1b[2K\x1b[A")
        except:
            delayed_print("\x1b[A\x1b[2K\x1b[A")

player_deploying_pokemon()

def player_desicion():
    global current_player_poke_health
    global current_enemy_poke_health
    global p_poke
    global e_poke

    delayed_print("\nIts Player's turn! Choose move (1) Switch poke (2) ")
    while True:
       try:
           b = int(input("\n> "))
           if b in range(1,3):
                if b == 1:
                    break
                elif b == 2:
                    player_deploying_pokemon()
                    show_healths()
                    break
           else:
               delayed_print("\x1b[A\x1b[2K\x1b[A")
       except:
           delayed_print("\x1b[A\x1b[2K\x1b[A")


    poke_items = p_poke.moves.items()
    poke_moves = list(p_poke.moves.keys())
    poke_values = list(p_poke.moves.values())
    i = 0
    for move,move_damage in poke_items:
        if isinstance(move_damage, int):
            delayed_print(f"\n{i}. {move}, Move damage: {move_damage}")
            i += 1
        elif isinstance(move_damage, str):
            if move == "Bubble":
                delayed_print(f"\n{i}. {move}, Trap the enemy inside bubble for 1 turn.")
                i += 1

    while True:
        try:
            a = int(input("\n> "))
            if a in range(0, len(poke_moves)):
                move_name = poke_moves[a]
                speacial_move_name = poke_values[a]
                break
            else:
                delayed_print("\x1b[A\x1b[2K\x1b[A")
        except:
            delayed_print("\x1b[A\x1b[2K\x1b[A")
    
    if isinstance(speacial_move_name, str):
        player_special_moves(speacial_move_name)
    
    else:
        delayed_print(f"\nPlayer's {p_poke.name} used {move_name}")
        take_damage = damage_calculator(p_poke, e_poke, move_name)
        current_enemy_poke_health -= take_damage
        e_poke.hp = current_enemy_poke_health

def enemy_desicion():
    global current_player_poke_health
    global current_enemy_poke_health
    global p_poke
    global e_poke

    
    poke_moves = list(e_poke.moves.keys())
    poke_values = list(e_poke.moves.values())
    c = random.randint(0, len(poke_moves)-1)
    move_name = poke_moves[c]
    speacial_move_name = poke_values[c]
    if isinstance(speacial_move_name, str):
        enemy_special_moves(speacial_move_name)

    else:
        delayed_print("\nIts Enemy's turn!")
        delayed_print(f"\nEnemy's {e_poke.name} used {move_name}")
        take_damage = damage_calculator(e_poke, p_poke, move_name)
        current_player_poke_health -= take_damage
        p_poke.hp = current_player_poke_health

show_healths()


def check_death():
    global current_turn

    if current_player_poke_health == 0:
        delayed_print(f"\nPlayer's {p_poke.name} is fainted!\x1b[4B\x1b[F")
        for poke in player_pokes:
            p_poke_health_check = poke.hp
            if p_poke_health_check > 0:
                player_deploying_pokemon()
                current_turn = TURN_PLAYER
                return False
        else:
            delayed_print("\x1b[3APlayer has no pokemon left. Enemy wins!")
            return True


while True:

    if current_turn == TURN_PLAYER:
       player_desicion()
       show_healths()
       if check_death() == True:
           break
       current_turn = TURN_ENEMY

    elif current_turn == TURN_ENEMY:
       enemy_desicion()
       show_healths()
       player_cant_use_bubble_second_time = False
       enemy_cant_use_buble_second_time = False
       if check_death() == True:
           break
       current_turn = TURN_PLAYER

       while True:
             try:
                 a = input("\nWrite (>) to continue. ")
                 if a == ">":
                     os.system("cls")
                     show_healths()
                     break
                 else:
                     print("\x1b[1A\x1b[2K\x1b[1A")
             except ValueError:
                 print("\x1b[1A\x1b[2K\x1b[1A")

    if skip_turn == TURN_ENEMY:
        delayed_print("\nEnemy's turn is skipped!\n")
        skip_turn = None
        player_cant_use_buble_second_time = True
        current_turn = TURN_PLAYER

    elif skip_turn == TURN_PLAYER:
        delayed_print("\nPLayer's turn is skipped!\n")
        skip_turn = None
        enemy_cant_use_buble_second_time = True
        current_turn = TURN_ENEMY

