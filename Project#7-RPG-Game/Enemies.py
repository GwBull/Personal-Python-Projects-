## this file has all the enemies the player can fight in the game


## this is the main enemies class, every enemy in the game is built from this
## it works like a blueprint, it says what every enemy needs to have
class enemies:
    ## __init__ runs when a new enemy is made
    ## it takes in the enemies name, health, attack power and defense
    def __init__(self, name, health, attack_power, defense):
        ## self means this enemy, so each enemy gets its own name and stats
        ## the name of the enemy e.g. Goblin
        self.name = name
        ## how much health the enemy has, when it gets to 0 the enemy is dead
        self.health = health
        ## how much damage the enemy does when it attacks
        self.attack_power = attack_power
        ## how much damage the enemy blocks when it gets hit
        self.defense = defense


## goblin is a type of enemy so it has (enemies) in the brackets
## this means it gets everything from the enemies class without writing it all again
class goblin(enemies):
    def __init__(self):
        ## super() means the enemies class above
        ## so this calls the enemies __init__ and gives it the goblins stats
        ## name = Goblin, health = 30, attack power = 5, defense = 2
        ## the goblin is the weakest enemy
        super().__init__("Goblin", 30, 5, 2)

## orc is also a type of enemy
class orc(enemies):
    def __init__(self):
        ## name = Orc, health = 50, attack power = 10, defense = 5
        ## the orc is stronger than the goblin
        super().__init__("Orc", 50, 10, 5)

## dragon is also a type of enemy
class dragon(enemies):
    def __init__(self):
        ## name = Dragon, health = 100, attack power = 20, defense = 10
        ## the dragon is the strongest enemy, like a boss
        super().__init__("Dragon", 100, 20, 10)
