## this file has the player's character for the game

## import brings in code that someone else already wrote so we can use it
## random is built into python, it lets us pick random numbers
## we use it so the damage is different every hit instead of the same every time
import random

## this is the character class, the player is made from this
## a class is like a blueprint, it says what stats the character has and what it can do
## then we use the blueprint to make an actual character e.g. hero = Character("Hero", 100, 20, 10)
class Character:
    ## __init__ runs automatically when a new character is made
    ## it takes in the name, health, attack and defense
    ## self is always first, it means the character being made right now
    def __init__(self, name, health, attack, defense):
        ## self.name = name saves the name inside this character so we can use it later
        ## without self. the name would be forgotten as soon as __init__ finishes
        ## the characters name e.g. Hero
        self.name = name
        ## how much health the character has, when it gets to 0 the character is dead
        self.health = health
        ## the most damage the character can do in one hit
        self.attack = attack
        ## how much damage the character blocks when it gets hit
        self.defense = defense
        ## how much gold the character has to spend in the shop
        self.gold = 50
        ## a list of the items the character has bought, it starts empty
        self.inventory = []
    ## construct a character with stats based on the class type

    ## a function inside a class is called a method
    ## this one gives back all the characters stats at once
    def get_stats(self):
        ## return sends a value back to whoever called the function
        ## here it sends back a dictionary, the words on the left are the keys
        ## and the self. values on the right are the characters stats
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
        ## random.randint(0, damage) picks a random whole number between 0 and damage
        ## random. means use the randint function from the random import at the top
        ## randint means random integer (integer = whole number, no decimals)
        ## the first number is the lowest it can pick and the second is the highest
        ## both ends count, so random.randint(0, 10) can give 0, 1, 2 ... all the way up to 10
        ## e.g. if damage is 10 one hit might do 3 and the next might do 8
        ## the brackets with , 0 at the end make a tuple, which is two values stuck together like (3, 0)
        ## NOTE: a tuple cant be taken away from health so this line causes an error at the moment
        damage_taken = (random.randint(0, damage), 0)
        ## -= means take away and save, so this is the same as self.health = self.health - damage_taken
        self.health -= damage_taken
        ## give back how much damage was taken so we can print it
        return damage_taken

    ## this runs when the character attacks an enemy
    ## enemy is the enemy being attacked e.g. a goblin from Enemies.py
    def attack_enemy(self, enemy):
        ## pick a random number between 0 and the characters attack
        ## e.g. if self.attack is 20 it picks anything from 0 to 20
        ## NOTE: the , 0 makes this a tuple too, same as in take_damage
        damage_dealt = (random.randint(0, self.attack), 0)
        ## tell the enemy to take that damage by calling the enemies take_damage method
        ## NOTE: the enemies class in Enemies.py doesnt have a take_damage method yet so this causes an error
        enemy.take_damage(damage_dealt)
        ## give back how much damage was dealt so we can print it
        return damage_dealt




