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
    ## damage is how much damage the hit does, the attacker has already picked the random number
    def take_damage(self, damage):
        ## -= means take away and save, so this is the same as self.health = self.health - damage
        self.health -= damage
        ## give back how much damage was taken so we can print it
        return damage

    ## this runs when the character attacks an enemy
    ## enemy is the enemy being attacked e.g. a goblin from Enemies.py
    def attack_enemy(self, enemy):
        ## random.randint(0, self.attack) picks a random whole number between 0 and the characters attack
        ## random. means use the randint function from the random import at the top
        ## randint means random integer (integer = whole number, no decimals)
        ## both ends count, so if self.attack is 20 it can pick anything from 0 to 20
        ## there is no , 0 on the end any more, that made a tuple like (3, 0) which cant be taken away from health
        damage_dealt = random.randint(0, self.attack)
        ## tell the enemy to take that damage by calling the enemies take_damage method in Enemies.py
        enemy.take_damage(damage_dealt)
        ## give back how much damage was dealt so we can print it
        return damage_dealt




