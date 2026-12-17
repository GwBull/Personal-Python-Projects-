## title screen logo for the game
## the r before the quotes makes it a "raw string" so Python doesn't
## treat the backslashes \ in the art as special characters

from turtle import home

import Character 

import Enemies

import Items

import random

import Misc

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

Charecter.get_stats()
## this prints outcharecter stats to the console, it will look like this:
## {'name': 'Hero', 'health': 100, 'attack': 20,
Levels.homebase(player)
