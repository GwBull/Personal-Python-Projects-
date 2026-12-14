## this file has the fights (levels) in the game

## import brings in the other files so we can use what is inside them
## e.g. import Enemies lets us use Enemies.goblin to make a goblin
import Character

import Enemies

import Items

## this is the first fight
## player is the players character and Enemy is the type of enemy to fight e.g. Enemies.goblin
def firstFight(player, Enemy):

    ## Enemy() with brackets uses the blueprint to make an actual enemy
    ## so Enemy is the blueprint and enemy (small e) is the real enemy we fight
    enemy = Enemy()
    ## save the player in a variable called character (this isnt used yet)
    character = player

    ## the while loop keeps the fight going as long as both are still alive
    ## and means both have to be true, so it stops when either health gets to 0
    ## NOTE: this uses Enemy (the blueprint) not enemy (the real enemy), so it causes an error
    while Enemy.health > 0 and player.health > 0:
        ## + joins the words together into one sentence
        ## the f at the start isnt needed here because there are no {} in it
        print(f"A wild " + Enemy.name + " appears!")
        ## an f string puts the value inside {} straight into the text
        ## e.g. if player.health is 100 it prints Your health: 100
        print(f"Your health: {player.health}")
        print(f"Enemy health: {Enemy.health}")

        ## show the player what they can do
        print("1. Attack")
        print("2. Run")

        ## input waits for the player to type something and press enter
        ## it always gives back text so the cases below use "1" not 1
        choice = input("Choose an action: ")

        ## match is like a switch, it checks the choice against each case
        match choice:

            ## 1 attacks the enemy
            case "1":
                ## this calls attack_enemy from Character.py
                ## it gives back how much damage was done and saves it in attack_enemy
                attack_enemy = player.attack_enemy(Enemy)
                print(f"You attack the {Enemy.name} for {attack_enemy} damage!")
            ## 2 runs away
            case "2":
                print("You run away!")
                ## break leaves the while loop so the fight ends
                break

## this is the second fight, it works like the first fight but you can also use a potion
## potion is the type of potion to use e.g. Items.potion
def SecondFight(player, Enemy,potion):
    ## make the real enemy from the blueprint
    enemy = Enemy()
    character = player
    ## make the real potion from the blueprint
    ## this replaces the blueprint in the potion variable with the actual potion
    potion = potion()

    ## keep fighting while both are alive
    ## NOTE: this uses Enemy (the blueprint) not enemy (the real enemy), same as the first fight
    while Enemy.health > 0 and player.health > 0:
        print(f"A wild " + Enemy.name + " appears!")
        print(f"Your health: {player.health}")
        print(f"Enemy health: {Enemy.health}")

        ## this fight has 3 choices because you can use a potion
        print("1. Attack")
        print("2. Use Potion")
        print("3. Run")

        choice = input("Choose an action: ")

        match choice:

            ## 1 attacks the enemy, same as the first fight
            case "1":
                attack_enemy = player.attack_enemy(Enemy)
                print(f"You attack the {Enemy.name} for {attack_enemy} damage!")
            ## 2 drinks the potion
            case "2":
                ## += means add and save, so this is the same as player.health = player.health + potion.health
                ## the potion has 5 health so this gives the player 5 more health
                player.health += potion.health
                print(f"You use a {potion.name} and heal for {potion.health} health!")
            ## 3 runs away
            case "3":
                print("You run away!")
                ## break leaves the while loop so the fight ends
                break