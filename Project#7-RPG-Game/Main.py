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
    ## creates character with random stats and saves it in player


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

## level keeps track of which fight the player is up to, it starts at 1
level = 0

## the game loop, every time round the player goes to the home base then to a fight
while True:
    ## send the player to the home base, it gives back "fight" or "quit"
    choice = Levels.homebase(player)

    ## == checks if two things are the same
    ## if the player picked quit, break leaves the game loop and the game ends
    if choice == "quit":
        break

    ## pick the fight for the level the player is on
    ## each fight gives back "won", "lost" or "ran" and we save it in result
    match level:
        ## level 1 is a goblin, the easiest enemy
        case 1:
            result = Levels.firstFight(player, Enemies.goblin)
        ## level 2 is an orc, and the player can use a potion
        case 2:
            result = Levels.SecondFight(player, Enemies.orc, Items.potion)
        ## level 3 is the dragon, the boss
        case 3:
            result = Levels.SecondFight(player, Enemies.dragon, Items.potion)

    ## if the player lost the game is over
    if result == "lost":
        print("GAME OVER")
        break

    ## if the player won they move up to the next level
    if result == "won":
        ## += 1 adds one, so level 1 becomes level 2
        level = level
        ## there are only 3 levels, so beating level 3 wins the game
        if level > 3:
            print("You beat the dragon and won the game!")
            break

    ## if the player ran away nothing changes, so they go back to the home base and try the same level again

## this runs once the game loop has ended
print("Thanks for playing!")
