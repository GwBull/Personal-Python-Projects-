# Character

The player's character. `Main.py` uses this blueprint to make the player at the start of the game, with random stats.

## Files

- `Character.py` – the `Character` class
- `__init__.py` – lets other files write `import Character` and use `Character.Character(...)`

## How the class works

### A class is a blueprint

A class describes what every character has (stats) and what every character can do (methods). The class on its own isn't a character. You use it to **make** characters, the same way one blueprint can build lots of houses.

```python
class Character:
    ...
```

### Making a character

Write the class name with brackets and give it the stats:

```python
player = Character.Character("Hero", 100, 10, 5)
```

The first `Character` is the folder or file, and the second is the class inside it. Each time you do this, you get a brand new character with its own stats. In Java this would be `new Character("Hero", 100, 10, 5)`.

### `__init__` sets up the new character

`__init__` runs automatically the moment a character is made. It works like a constructor in Java.

```python
def __init__(self, name, health, attack, defense):
    self.name = name
    self.health = health
    self.attack = attack
    self.defense = defense
    self.gold = 50
    self.inventory = []
```

- The values in the brackets (`"Hero", 100, 10, 5`) go into `name`, `health`, `attack` and `defense`, in that order.
- `gold` and `inventory` aren't in the brackets, so every character starts with 50 gold and an empty list.

### What `self` means

`self` means "this character", the one being made or used right now. `self.health = health` saves the health **inside** this character, so it's still there later. Without `self.`, the value would be forgotten as soon as `__init__` finished. It's the same idea as `this` in Java.

Because each character has its own `self`, two characters can have different health:

```python
a = Character.Character("A", 100, 10, 5)
b = Character.Character("B", 80, 12, 3)
a.health   # 100
b.health   # 80
```

### Methods: what a character can do

A method is a function written inside a class. You call it on a character with a dot, and Python fills in `self` for you:

```python
player.attack_enemy(enemy)   # inside the method, self is player
```

## Stats

| Stat | What it means |
|---|---|
| `name` | the character's name |
| `health` | when it gets to 0 the player loses |
| `attack` | the most damage the player can do in one hit |
| `defense` | how much damage gets blocked (not used yet) |
| `gold` | money to spend in the shop, starts at 50 |
| `inventory` | a list of the items the player has bought, starts empty |

## Methods

- **`get_stats()`** gives back all the stats as a dictionary, e.g. `{"name": "Hero", "health": 100, ...}`.
- **`attack_enemy(enemy)`** uses `random.randint(0, self.attack)` to pick a random damage, then calls the enemy's own `take_damage` so the enemy loses that much health. It gives back the damage so the fight can print it.
- **`take_damage(damage)`** takes the damage away from `health` with `self.health -= damage`.

## How it's used in the game

1. `Main.py` makes one player with random stats in `create_random_character()`.
2. That same `player` is passed into every fight, the home base and the shop.
3. Each of those changes the player's `health`, `gold` and `inventory` directly. It's always the same player, so the changes carry over for the whole game.
