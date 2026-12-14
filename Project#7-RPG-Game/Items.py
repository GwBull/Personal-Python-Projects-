## this file has all the items the player can find and use in the game

## this is the main items class, every item in the game is built from this
## a class is like a blueprint, it says what every item needs to have
## every item has a name and a description
class items:
    ## __init__ runs automatically when a new item is made
    ## self is always first, it means the item being made right now
    def __init__(self, name, description):
        ## save the name inside this item e.g. Potion
        self.name = name
        ## save a short sentence about what the item is so we can show it to the player
        self.description = description

## potion is a type of item so it has (items) in the brackets
## this is called inheritance, it gets the name and description from the items class
class potion(items):
    ## the potion is always the same so it only needs self, you make one with potion()
    def __init__(self):
        ## super() means the parent class, which is the items class above
        ## this gives the items class the potions name and description
        super().__init__("Potion", "A small vial of healing liquid.")
        ## the potion also gets its own extra stat that other items dont have
        ## this is how much health it gives back when the player drinks it
        ## the + in +5 doesnt do anything, +5 is just the same as 5
        self.health = +5  # Example healing value for the potion


## sword is also a type of item
class sword(items):
    def __init__(self):
        super().__init__("Sword", "A sharp blade for close combat.")
        ## the sword gets an extra attack stat
        ## this is how much attack it should add to the player when they use it
        self.attack = +5  # Example attack value for the sword

## shield is also a type of item
class shield(items):
    def __init__(self):
        super().__init__("Shield", "A sturdy shield for defense.")
        ## the shield gets an extra defense stat
        ## this is how much defense it should add to the player when they use it
        self.defense = +5  # Example defense value for the shield
