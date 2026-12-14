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

    ## to use getter like we would do in java it would be like this:
    ## hero = Character("Hero", 100, 20, 10)    
    ## print(hero.health)  # Output: 100

    def take_damage(self, damage):
        damage_taken = (damage - self.defense, 0)
        self.health -= damage_taken
        return damage_taken

    def attack_enemy(self, enemy):
        damage_dealt = (self.attack - enemy.defense, 0)
        enemy.take_damage(damage_dealt)
        return damage_dealt

    
    

