import Character

import Enemies

import Items

def firstFight(player, Enemy):

    enemy = Enemy()
    character = player

    while Enemy.health > 0 and player.health > 0:
        print(f"A wild " + Enemy.name + " appears!")
        print(f"Your health: {player.health}")
        print(f"Enemy health: {Enemy.health}")

        print("1. Attack")
        print("2. Run")

        choice = input("Choose an action: ")

        match choice:

            case "1":
                attack_enemy = player.attack_enemy(Enemy)
                print(f"You attack the {Enemy.name} for {attack_enemy} damage!")
            case "2":
                print("You run away!")
                break

def SecondFight(player, Enemy,potion):
    enemy = Enemy()
    character = player
    potion = potion()

    while Enemy.health > 0 and player.health > 0:
        print(f"A wild " + Enemy.name + " appears!")
        print(f"Your health: {player.health}")
        print(f"Enemy health: {Enemy.health}")

        print("1. Attack")
        print("2. Use Potion")
        print("3. Run")

        choice = input("Choose an action: ")

        match choice:

            case "1":
                attack_enemy = player.attack_enemy(Enemy)
                print(f"You attack the {Enemy.name} for {attack_enemy} damage!")
            case "2":
                player.health += potion.health
                print(f"You use a {potion.name} and heal for {potion.health} health!")
            case "3":
                print("You run away!")
                break