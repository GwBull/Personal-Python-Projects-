# Levels

The fights and the home base. These are functions, not classes. `Main.py` calls them in its game loop.

## Files

- `Levels.py` – the fights, the home base and the home base logo
- `__init__.py` – lets other files write `import Levels` and use `Levels.homebase(player)` etc.

## Functions

| Function | What it does | Gives back |
|---|---|---|
| `firstFight(player, Enemy)` | a fight where you can attack or run | `"won"`, `"lost"` or `"ran"` |
| `SecondFight(player, Enemy, potion)` | the same, but you can also drink a potion | `"won"`, `"lost"` or `"ran"` |
| `fight_result(player, enemy)` | used by both fights to say who won, and gives 20 gold for a win | `"won"` or `"lost"` |
| `homebase(player)` | shows the logo and a menu: rest, next fight, shop or quit | `"fight"` or `"quit"` |

## How a fight works

1. The enemy blueprint (e.g. `Enemies.goblin`) is used to make a real enemy.
2. Each turn you pick an action. If the enemy is still alive, it hits back.
3. The fight ends when someone's health gets to 0, or when you run away.

The functions use `return` to give back what happened, and `Main.py` uses that to decide where the player goes next. There's a longer explanation of `break` vs `return` in the comments at the end of `Levels.py`.
