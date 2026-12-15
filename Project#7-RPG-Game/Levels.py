## this file has the fights (levels) in the game

## import brings in the other files so we can use what is inside them
## e.g. import Enemies lets us use Enemies.goblin to make a goblin
## Character.py has the Character class the player is made from
import Character

## Enemies.py has the enemy blueprints e.g. Enemies.goblin
import Enemies

## Items.py has the item blueprints e.g. Items.potion
import Items

## Misc.py has the shop, so we can call Misc.entershop(player)
import Misc

## the home base logo, shown when the player arrives at the home base
## the r before the quotes makes it a raw string so the backslashes \ in the art print properly
## the three quotes let the text go over lots of lines
HOME_BASE = r"""
            ~~~  H O M E   B A S E  ~~~
  +-------------------------------------------+
  |        /\                     ^   ^       |
  |       /  \                   ^^^ ^^^      |
  |      /____\                 ^^^^^^^^^     |
  |      | $$ |                   |   |       |
  |      |_||_|                               |
  |       SHOP                                |
  |         |                                 |
  |         |_________ (  YOU  )              |
  |                        |                  |
  |                        |                  |
  |                    [  EXIT  ]             |
  +-------------------------------------------+
"""

## this is the first fight
## player is the players character and Enemy is the type of enemy to fight e.g. Enemies.goblin
## def makes a function, the code inside only runs when firstFight(...) is called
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
        ## show how much health the enemy has left
        print(f"Enemy health: {Enemy.health}")

        ## show the player what they can do
        ## option 1 is to attack
        print("1. Attack")
        ## option 2 is to run away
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
                ## tell the player how much damage they did
                print(f"You attack the {Enemy.name} for {attack_enemy} damage!")
            ## 2 runs away
            case "2":
                ## tell the player they ran away
                print("You run away!")
                ## break leaves the while loop so the fight ends
                break

## this is the second fight, it works like the first fight but you can also use a potion
## potion is the type of potion to use e.g. Items.potion
def SecondFight(player, Enemy,potion):
    ## make the real enemy from the blueprint
    enemy = Enemy()
    ## save the player in a variable called character (this isnt used yet)
    character = player
    ## make the real potion from the blueprint
    ## this replaces the blueprint in the potion variable with the actual potion
    potion = potion()

    ## keep fighting while both are alive
    ## NOTE: this uses Enemy (the blueprint) not enemy (the real enemy), same as the first fight
    while Enemy.health > 0 and player.health > 0:
        ## say which enemy the player is fighting
        print(f"A wild " + Enemy.name + " appears!")
        ## show the players health
        print(f"Your health: {player.health}")
        ## show the enemys health
        print(f"Enemy health: {Enemy.health}")

        ## this fight has 3 choices because you can use a potion
        ## option 1 is to attack
        print("1. Attack")
        ## option 2 is to drink the potion
        print("2. Use Potion")
        ## option 3 is to run away
        print("3. Run")

        ## wait for the player to type 1, 2 or 3 and save it in choice
        choice = input("Choose an action: ")

        ## check what the player typed against each case below
        match choice:

            ## 1 attacks the enemy, same as the first fight
            case "1":
                ## attack the enemy and save how much damage was done
                attack_enemy = player.attack_enemy(Enemy)
                ## tell the player how much damage they did
                print(f"You attack the {Enemy.name} for {attack_enemy} damage!")
            ## 2 drinks the potion
            case "2":
                ## += means add and save, so this is the same as player.health = player.health + potion.health
                ## the potion has 5 health so this gives the player 5 more health
                player.health += potion.health
                ## tell the player how much they healed
                print(f"You use a {potion.name} and heal for {potion.health} health!")
            ## 3 runs away
            case "3":
                ## tell the player they ran away
                print("You run away!(this will take you back to the home base)")
                ## break leaves the while loop so the fight ends
                break

## start the game at the home base, where the player can rest or go to the next fight
## this will happen after every fight if the player chooses to go back to the home base, so it is a function that can be called from anywhere
## HOME_BASE doesnt need to go in the brackets, it is made at the top of this file so homebase can already see it
def homebase(player):
    ## show the home base logo once when the player arrives
    ## it is indented so it is inside homebase, and it is before the loop so it doesnt show again every time the menu comes back
    print(HOME_BASE)

    ## the while loop keeps the player at the home base until they leave or quit
    ## it is indented so it is inside homebase and only runs when homebase is called
    ## True with a capital T means the loop never stops by itself, only break or exit() can stop it
    while True:
        ## the menu and input are inside the loop so the player can choose again each time
        ## tell the player where they are
        print("You are at the home base.")
        ## show the players health
        print(f"Your health: {player.health}")
        ## option 1 is to rest and heal
        print("1. Rest(this will heal you for 10 health)")
        ## option 2 is to leave and go to the next fight
        print("2. Go to the next fight")
        ## option 3 is to go to the shop
        print("3. buy items(in the shop )")
        ## option 4 is to quit the game
        print("4. Quit the game")
        ## wait for the player to type 1, 2, 3 or 4 and save it in choice
        choice = input("Choose an action: ")

        ## choice has a small c, it must match the variable name above exactly
        match choice:
            ## 1 rests
            case "1":
                ## add 10 to the players health
                player.health += 10
                ## tell the player how much they healed and their new health
                print(f"You rest and heal for 10 health! Your health is now {player.health}.")
            ## 2 goes to the next fight
            case "2":
                ## tell the player they are leaving
                print("You leave the home base and go to the next fight.")
                ## break leaves the while loop so homebase ends and the next fight can start
                break
            ## 3 opens the shop
            case "3":
                ## tell the player they are going to the shop
                print("You go to the shop.")
                ## entershop is in Misc.py so we use Misc. in front of it
                ## no break, so after shopping the player comes back to this menu
                Misc.entershop(player)
            ## 4 quits the game
            case "4":
                ## tell the player the game is closing
                print("You quit the game.")
                ## break leaves the while loop so homebase ends
                break

## ------------------------------------------------------------
## where does break send the player?
## ------------------------------------------------------------
## break ends the while loop it is inside
## python then carries on from the first line after that loop
## in every function in this file nothing comes after the loop, so the function ends
## when a function ends python goes back to the line that called it and carries on from there
##
## firstFight  - 2. Run         -> the fight ends, goes back to whoever called firstFight
## SecondFight - 3. Run         -> the fight ends, goes back to whoever called SecondFight
## homebase    - 2. Next fight  -> homebase ends, goes back to whoever called homebase
## homebase    - 4. Quit        -> same as Next fight for now
##
## so break does not pick where the player goes
## the order of the lines in Main.py decides what happens next e.g.
##
##     Levels.firstFight(player, Enemies.goblin)                  ## the fight starts here
##     Levels.homebase(player)                                    ## running from the fight lands here
##     Levels.SecondFight(player, Enemies.goblin, Items.potion)   ## next fight (or quit) at home base lands here
##
## right now Main.py only shows the title screen, so after any break the game just ends
