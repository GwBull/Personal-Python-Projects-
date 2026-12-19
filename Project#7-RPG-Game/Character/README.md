# Character

The player's character. `Main.py` uses this blueprint to make the player at the start of the game, with random stats.

## Files

- `Character.py` – the `Character` class
- `__init__.py` – lets other files write `import Character` and use `Character.Character(...)`

## The `Character` class

Make one with `Character.Character(name, health, attack, defense)`, e.g. `Character.Character("Hero", 100, 10, 5)`.

| Stat | What it means |
|---|---|
| `name` | the character's name |
| `health` | when it gets to 0 the player loses |
| `attack` | the most damage the player can do in one hit |
| `defense` | how much damage gets blocked (not used yet) |
| `gold` | money to spend in the shop, starts at 50 |
| `inventory` | a list of the items the player has bought, starts empty |

## Methods

- `get_stats()` – gives back all the stats as a dictionary
- `attack_enemy(enemy)` – picks a random damage from 0 up to `attack` and hits the enemy with it
- `take_damage(damage)` – takes the damage away from `health`
