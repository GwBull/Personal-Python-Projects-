# Items

The items the player can buy in the shop and use.

## Files

- `Items.py` – the `items` parent class and each type of item
- `__init__.py` – lets other files write `import Items` and use `Items.potion()` etc.

## The `items` class

This is the parent class. Every item is built from it, so they all have a `name` and a `description`.

## The items

| Item | Extra stat | Shop price | What it does |
|---|---|---|---|
| `potion` | `health = 5` | 10 gold | heals the player in the second and third fights |
| `sword` | `attack = 5` | 20 gold | will add to the player's attack (not done yet) |
| `shield` | `defense = 5` | 15 gold | will add to the player's defense (not done yet) |
