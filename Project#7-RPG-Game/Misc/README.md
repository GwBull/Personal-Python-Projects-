# Misc

Extra parts of the game that aren't fights. At the moment that's the shop.

## Files

- `Misc.py` – the shop
- `__init__.py` – lets other files write `import Misc` and use `Misc.entershop(player)`

## `entershop(player)`

Opens the shop from the home base. It's a **function, not a class**: it runs the shop and then finishes.

| Option | Cost |
|---|---|
| Potion | 10 gold |
| Sword | 20 gold |
| Shield | 15 gold |
| Leave the shop | – |

## How it works

1. **The player is passed in.** The home base calls `Misc.entershop(player)`, so the shop changes the same player's gold and inventory as the rest of the game.
2. **A `while True` loop** shows the menu and asks for a choice each time round, so you can buy more than one thing.
3. **Each item has a gold check** using `if`/`else`:
   ```python
   if player.gold >= 10:
       player.gold -= 10
       player.inventory.append(Items.potion())
   else:
       print("You don't have enough gold!")
   ```
   - `>=` means "more than or equal to", so you need at least 10 gold.
   - `-=` takes the cost away from your gold.
   - `Items.potion()` makes a real potion from the blueprint in the Items class, and `.append()` adds it to the end of your inventory list.
4. **Leaving uses `break`,** which ends the loop. The function finishes and you go back to the home base menu.
