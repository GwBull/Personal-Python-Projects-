
class items:
    def __init__(self, name, description):
        self.name = name
        self.description = description

class potion(items):
    def __init__(self):
        super().__init__("Potion", "A small vial of healing liquid.")
        self.health = +5  # Example healing value for the potion
        

class sword(items):
    def __init__(self):
        super().__init__("Sword", "A sharp blade for close combat.")
        self.attack = +5  # Example attack value for the sword

class shield(items):
    def __init__(self):
        super().__init__("Shield", "A sturdy shield for defense.")
        self.defense = +5  # Example defense value for the shield
