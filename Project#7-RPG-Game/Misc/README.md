# Misc

Extra parts of the game that aren't fights. At the moment that's the shop.

## Files

- `Misc.py` – the shop
- `__init__.py` – lets other files write `import Misc` and use `Misc.entershop(player)`

## `entershop(player)`

Opens the shop from the home base. The player can keep buying until they choose to leave.

| Option | Cost |
|---|---|
| Potion | 10 gold |
| Sword | 20 gold |
| Shield | 15 gold |

Bought items go into `player.inventory`. If the player doesn't have enough gold, the shop tells them and nothing is bought.
