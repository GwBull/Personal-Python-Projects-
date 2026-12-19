# Items

The items the player can buy in the shop and use.

## Files

- `Items.py` – the `items` parent class and each type of item
- `__init__.py` – lets other files write `import Items` and use `Items.potion()` etc.

## How the classes work

### The parent class: `items`

`items` is the main blueprint. Every item in the game has a name and a description:

```python
class items:
    def __init__(self, name, description):
        self.name = name
        self.description = description
```

`__init__` runs automatically when an item is made, and `self.` saves the values inside that item. (There's more on `__init__` and `self` in the [Character README](../Character/README.md).)

### Child classes and inheritance

Each item type is built from `items` using **inheritance**, the same idea as `extends` in Java:

```python
class potion(items):
    def __init__(self):
        super().__init__("Potion", "A small vial of healing liquid.")
        self.health = 5
```

- **`(items)` in the brackets** means "potion is built from items", so it gets `name` and `description`.
- **`super().__init__(...)`** runs the parent's `__init__` to set the name and description.
- **The line after it adds an extra stat** that only potions have, `health`. The sword adds `attack` and the shield adds `defense`.

So a child class gets everything from the parent **and** can add its own extra stats.

### Making an item

`Items.potion` (no brackets) is the blueprint. `Items.potion()` (with brackets) makes a real potion:

```python
p = Items.potion()
p.name      # "Potion"
p.health    # 5
```

The shop does this when you buy something, and adds the new item to your inventory:

```python
player.inventory.append(Items.potion())
```

## The items

| Item | Extra stat | Shop price | What it does |
|---|---|---|---|
| `potion` | `health = 5` | 10 gold | heals the player in the second and third fights |
| `sword` | `attack = 5` | 20 gold | will add to the player's attack (not done yet) |
| `shield` | `defense = 5` | 15 gold | will add to the player's defense (not done yet) |

## Adding a new item

Make a new class built from `items`, give it a name and description, and add any extra stat:

```python
class bow(items):
    def __init__(self):
        super().__init__("Bow", "Shoots arrows from far away.")
        self.attack = 8
```
