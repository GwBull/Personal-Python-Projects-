# Enemies

All the enemies the player can fight.

## Files

- `Enemies.py` – the `enemies` parent class and each type of enemy
- `__init__.py` – lets other files write `import Enemies` and use `Enemies.goblin` etc.

## How the classes work

### The parent class: `enemies`

`enemies` is the main blueprint. It says what **every** enemy has and can do:

```python
class enemies:
    def __init__(self, name, health, attack_power, defense):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.defense = defense
```

`__init__` runs automatically when an enemy is made and saves its stats inside it with `self.`. (`self` means "this enemy". There's more on `self` in the [Character README](../Character/README.md).)

### Child classes and inheritance

`goblin`, `orc` and `dragon` are each a **type of** enemy, so they're built from `enemies`. This is called **inheritance**, and it's the same as `extends` in Java:

```python
class goblin(enemies):
    def __init__(self):
        super().__init__("Goblin", 30, 5, 2)
```

- **`(enemies)` in the brackets** means "goblin is built from enemies". The goblin gets all of the parent's stats and methods without writing them again.
- **`super()`** means the parent class. `super().__init__(...)` runs the parent's `__init__` and gives it the goblin's stats.
- **The goblin's `__init__` only takes `self`.** A goblin's stats are always the same, so you make one with just `goblin()`, with no numbers.

### Why use a parent class?

`take_damage` and `attack_player` are written **once**, in `enemies`, and every enemy type gets them. To add a new enemy, like a troll, you only write its name and stats:

```python
class troll(enemies):
    def __init__(self):
        super().__init__("Troll", 70, 15, 8)
```

### Blueprint vs real enemy

`Enemies.goblin` (no brackets) is the **blueprint**. `Enemies.goblin()` (with brackets) **makes a real goblin**. The fights are given the blueprint and make a fresh enemy each time:

```python
enemy = Enemy()   # Enemy is the blueprint, enemy is the real one
```

That way every fight starts with an enemy on full health, even if you ran away from the last one.

## Stats

| Stat | What it means |
|---|---|
| `name` | the enemy's name |
| `health` | when it gets to 0 the enemy is defeated |
| `attack_power` | the most damage the enemy can do in one hit |
| `defense` | how much damage gets blocked (not used yet) |

## Methods

- **`take_damage(damage)`** takes the damage away from `health`. The player's `attack_enemy` calls this.
- **`attack_player(player)`** uses `random.randint(0, self.attack_power)` to pick a random damage, then calls the player's `take_damage`. It gives back the damage so the fight can print it.

## The enemies

| Enemy | Health | Attack | Defense | Used in |
|---|---|---|---|---|
| `goblin` | 30 | 5 | 2 | Level 1 |
| `orc` | 50 | 10 | 5 | Level 2 |
| `dragon` | 100 | 20 | 10 | Level 3 (the boss) |
