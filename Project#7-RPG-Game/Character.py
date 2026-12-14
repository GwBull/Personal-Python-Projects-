## this file has the player's character for the game

## random lets us pick random numbers so the damage is different every hit
import random

## this is the character class, the player is made from this
## it works like a blueprint, it says what stats the character has and what it can do
class Character:
    ## __init__ runs when a new character is made
    ## it takes in the name, health, attack and defense
    def __init__(self, name, health, attack, defense):
        ## self means this character, so each character gets its own stats
        ## the characters name e.g. Hero
        self.name = name
        ## how much health the character has, when it gets to 0 the character is dead
        self.health = health
        ## the most damage the character can do in one hit
        self.attack = attack
        ## how much damage the character blocks when it gets hit
        self.defense = defense
    ## construct a character with stats based on the class type

    def get_stats(self):
        ## puts all the stats into a dictionary and gives it back
        return {
            "name": self.name,
            "health": self.health,
            "attack": self.attack,
            "defense": self.defense
        }
    ## this function returns the character's stats as a dictionary
    ## for example if you call get_stats() on a character named "Hero" with 100 health, 20 attack, and 10 defense, it will return:
    ## {"name": "Hero", "health": 100, "attack": 20, "defense": 10}

    ## to use getter like we would do in java it would be like this:
    ## hero = Character("Hero", 100, 20, 10)
    ## print(hero.health)  # Output: 100

    ## this runs when the character gets hit
    ## damage is the most damage the attacker can do
    def take_damage(self, damage):
        ## pick a random number between 0 and the damage so every hit is different
        damage_taken = (random.randint(0, damage), 0)
        ## take the damage away from the characters health
        self.health -= damage_taken
        ## give back how much damage was taken so we can print it
        return damage_taken

    ## this runs when the character attacks an enemy
    ## enemy is the enemy being attacked e.g. a goblin from Enemies.py
    def attack_enemy(self, enemy):
        ## pick a random number between 0 and the characters attack
        damage_dealt = (random.randint(0, self.attack), 0)
        ## tell the enemy to take that damage
        enemy.take_damage(damage_dealt)
        ## give back how much damage was dealt so we can print it
        return damage_dealt




