import random 

class Character:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
    ## construct a character with stats based on the class type

    def get_stats(self):
        return {
            "name": self.name,
            "health": self.health,
            "attack": self.attack,
            "defense": self.defense
        }
    ## this function returns the character's stats as a dictionary
    ## for example if you call get_stats() on a character named "Hero" with 100 health, 20 attack, and 10 defense, it will return:

    ## to 
    

