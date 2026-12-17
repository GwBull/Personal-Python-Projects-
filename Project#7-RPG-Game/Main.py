## title screen logo for the game
## the r before the quotes makes it a "raw string" so Python doesn't
## treat the backslashes \ in the art as special characters

import Character

import Enemies

import Items

## random lets us pick random numbers for the players stats
import random

import Misc

## Levels.py has the fights and the home base
import Levels

LOGO = r"""
    ____  ___  ______________    ______   ____  __  ___________________
   / __ )/   |/_  __/_  __/ /   / ____/  / __ \/ / / / ____/ ___/_  __/
  / __  / /| | / /   / / / /   / __/    / / / / / / / __/  \__ \ / /
 / /_/ / ___ |/ /   / / / /___/ /___   / /_/ / /_/ / /___ ___/ // /
/_____/_/  |_/_/   /_/ /_____/_____/   \___\_\____/_____//____//_/

                    ⚔  Fight. Survive. Level up.  ⚔
"""

def show_title():
    print(LOGO)
    input("                      Press Enter to begin...")

## this makes the player with random stats at the start of the game
## it gives back the new player so the rest of the game can use it
def create_random_character():
    ## ask the player what their character is called
    name = input("What is your character's name? ")

    ## random.randint(low, high) picks a whole number between low and high, both ends count
    ## health is somewhere between 80 and 120
    health = random.randint(80, 120)
    ## attack is the most damage the player can do in one hit, between 5 and 15
    attack = random.randint(5, 15)
    ## defense is how much damage gets blocked, between 1 and 10
    defense = random.randint(1, 10)

    ## use the Character blueprint from Character.py to make the real player
    ## the order has to match __init__ in Character.py: name, health, attack, defense
    player = Character.Character(name, health, attack, defense)

    ## show the player what they rolled
    print(f"\n{player.name}'s stats:")
    print(f"Health: {player.health}")
    print(f"Attack: {player.attack}")
    print(f"Defense: {player.defense}")
    print(f"Gold: {player.gold}\n")

    ## return sends the player back to whoever called this function
    return player

## this is where the game actually starts
## show the title screen first
show_title()
## make the player with random stats and save them in player
player = create_random_character()
## send the player to the home base
Levels.homebase(player)
## starts the player at home base 
