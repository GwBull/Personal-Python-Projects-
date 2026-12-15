## this file has extra parts of the game like the shop

## import Items lets us make potions, swords and shields e.g. Items.potion()
import Items

## the shop, where the player can spend gold on items
def entershop(player):
    ## the while loop keeps the player in the shop until they choose to leave
    while True:
        print(f"Your health: {player.health}")
        print(f"Your gold: {player.gold}")
        print("1. buy a potion for 10 gold")
        print("2. buy a sword for 20 gold")
        print("3. buy a shield for 15 gold")
        print("4. leave the shop")
        ## ask inside the loop so the player can choose again each time
        choice = input("Choose an action: ")

        match choice:
            case "1":
                if player.gold >= 10:
                    player.gold -= 10
                    ## Items.potion() makes a real potion from the blueprint and adds it to the inventory
                    player.inventory.append(Items.potion())
                    print("You bought a potion!")
                else:
                    print("You don't have enough gold!")
            case "2":
                if player.gold >= 20:
                    player.gold -= 20
                    player.inventory.append(Items.sword())
                    print("You bought a sword!")
                else:
                    print("You don't have enough gold!")
            case "3":
                if player.gold >= 15:
                    player.gold -= 15
                    player.inventory.append(Items.shield())
                    print("You bought a shield!")
                else:
                    print("You don't have enough gold!")
            case "4":
                print("You leave the shop.")
                ## break leaves the while loop so the shop ends
                break
