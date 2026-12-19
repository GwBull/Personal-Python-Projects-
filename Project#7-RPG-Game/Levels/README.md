# Levels

The fights and the home base. These are **functions, not classes**: they don't make anything, they just run part of the game. `Main.py` calls them in its game loop.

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

## How it works

### Things are passed in, not made here

The fights don't make the player. They're **given** the player through the brackets, so they change the same player as the rest of the game. They're also given the enemy **blueprint** (e.g. `Enemies.goblin`) and make a fresh enemy from it:

```python
def firstFight(player, Enemy):
    enemy = Enemy()   # make a real enemy from the blueprint
```

### How a fight works

1. A real enemy is made from the blueprint, and "A wild Goblin appears!" is printed.
2. A `while` loop keeps going while both the player and the enemy have health left.
3. Each turn, you pick an action with `match`/`case`. Attacking calls `player.attack_enemy(enemy)` from the Character class.
4. If the enemy is still alive, it hits back with `enemy.attack_player(player)` from the Enemies class.
5. When someone's health gets to 0 the loop ends, and `fight_result` says who won.

Running away uses `return "ran"`, which ends the fight straight away.

### How the home base works

The logo prints once, then a `while True` loop shows the menu until you pick "next fight" or "quit". Resting and shopping don't end the loop, so you come back to the menu afterwards.

### Why the functions give back a word

Each function uses `return` to give back what happened, e.g. `"won"` or `"quit"`. `Main.py` saves that word and uses it to decide what happens next:

```python
result = Levels.firstFight(player, Enemies.goblin)
if result == "lost":
    print("GAME OVER")
```

That way `Levels.py` only runs the fights, and `Main.py` decides the order of the game. There's a longer explanation of `break` vs `return` in the comments at the end of `Levels.py`.
