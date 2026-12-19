## this file has all the enemies the player can fight in the game
## other files use them by importing this file e.g. import Enemies in Levels.py

## random lets the enemy do a different amount of damage each hit
import random


## this is the main enemies class, every enemy in the game is built from this
## a class is like a blueprint, it says what every enemy needs to have
## this one is called the parent class because the other enemies are built from it
class enemies:
    ## __init__ runs automatically when a new enemy is made
    ## it takes in the enemies name, health, attack power and defense
    ## self is always first, it means the enemy being made right now
    def __init__(self, name, health, attack_power, defense):
        ## self means this enemy, so each enemy gets its own name and stats
        ## e.g. two goblins can have different health after one gets hit
        ## the name of the enemy e.g. Goblin
        self.name = name
        ## how much health the enemy has, when it gets to 0 the enemy is dead
        self.health = health
        ## how much damage the enemy does when it attacks
        self.attack_power = attack_power
        ## how much damage the enemy blocks when it gets hit
        self.defense = defense

    ## this runs when the enemy gets hit, it works the same as take_damage in Character.py
    ## because it is in the parent class, goblins, orcs and dragons all get it too
    def take_damage(self, damage):
        ## take the damage away from the enemies health
        self.health -= damage
        ## give back how much damage was taken
        return damage

    ## this runs when the enemy hits the player back
    ## player is the players character from Character.py
    def attack_player(self, player):
        ## import random has to be at the top of the file for this to work
        ## pick a random number between 0 and the enemies attack power
        damage_dealt = random.randint(0, self.attack_power)
        ## tell the player to take that damage by calling take_damage in Character.py
        player.take_damage(damage_dealt)
        ## give back how much damage was dealt so we can print it
        return damage_dealt


## goblin is a type of enemy so it has (enemies) in the brackets
## this is called inheritance, the goblin is the child class and enemies is the parent
## this means it gets everything from the enemies class without writing it all again
class goblin(enemies):
    ## the goblins __init__ only needs self because the stats are always the same
    ## so you can make one with just goblin() and no numbers
    def __init__(self):
        ## super() means the parent class, which is the enemies class above
        ## so this calls the enemies __init__ and gives it the goblins stats
        ## the numbers go in the same order as the enemies __init__
        ## name = Goblin, health = 30, attack power = 5, defense = 2
        ## the goblin is the weakest enemy
        super().__init__("Goblin", 30, 5, 2)

## orc is also a type of enemy so it gets everything from enemies too
class orc(enemies):
    def __init__(self):
        ## name = Orc, health = 50, attack power = 10, defense = 5
        ## the orc is stronger than the goblin
        super().__init__("Orc", 50, 10, 5)

## dragon is also a type of enemy so it gets everything from enemies too
class dragon(enemies):
    def __init__(self):
        ## name = Dragon, health = 100, attack power = 20, defense = 10
        ## the dragon is the strongest enemy, like a boss
        super().__init__("Dragon", 100, 20, 10)
