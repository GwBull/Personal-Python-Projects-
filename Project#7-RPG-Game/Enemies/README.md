# Enemies

All the enemies the player can fight.

## Files

- `Enemies.py` – the `enemies` parent class and each type of enemy
- `__init__.py` – lets other files write `import Enemies` and use `Enemies.goblin` etc.

## The `enemies` class

This is the parent class. Every enemy is built from it, so they all get the same stats and methods. This is called inheritance.

| Stat | What it means |
|---|---|
| `name` | the enemy's name |
| `health` | when it gets to 0 the enemy is defeated |
| `attack_power` | the most damage the enemy can do in one hit |
| `defense` | how much damage gets blocked (not used yet) |

### Methods

- `take_damage(damage)` – takes the damage away from `health`
- `attack_player(player)` – picks a random damage from 0 up to `attack_power` and hits the player with it

## The enemies

| Enemy | Health | Attack | Defense | Used in |
|---|---|---|---|---|
| `goblin` | 30 | 5 | 2 | Level 1 |
| `orc` | 50 | 10 | 5 | Level 2 |
| `dragon` | 100 | 20 | 10 | Level 3 (the boss) |

Each one only needs `goblin()`, `orc()` or `dragon()` with no numbers, because their stats are always the same.
