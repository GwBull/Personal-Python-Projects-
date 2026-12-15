def entershop(player):
     print(f"Your health: {player.health}")
     print("1. buy a potion for 10 gold")
     print("2. buy a sword for 20 gold")
     print("3. buy a shield for 15 gold")
     print("4. leave the shop")
     choice = input("Choose an action: ")

match choice:
    case "1":
        if player.gold >= 10:
                player.gold -= 10
                player.inventory.append(potion())
                print("You bought a potion!")
        else:
                print("You don't have enough gold!")
    case "2":
        if player.gold >= 20:
                player.gold -= 20
                player.inventory.append(sword())
                print("You bought a sword!")
        else:
                print("You don't have enough gold!")
    case "3":
        if player.gold >= 15:
                player.gold -= 15
                player.inventory.append(shield())
                print("You bought a shield!")
        else:
                print("You don't have enough gold!")
    case "4":
            print("You leave the shop.")