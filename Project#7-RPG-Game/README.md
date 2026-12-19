# Project #7 – RPG Game 🚧 *(In progress)*

A text-based RPG (role-playing game) played in the command line, written in Python. You start with random stats, then go between a home base and three fights, each harder than the last, until you beat the dragon or get defeated.

## How the game works

1. A title screen, then you name your character and get random health, attack and defense.
2. At the **home base** you can rest to heal, visit the **shop**, go to the next fight or quit.
3. Each fight is turn-based: you attack (or drink a potion), then the enemy hits back.
   - **Win:** you get 20 gold and move up to the next level.
   - **Run away:** you go back to the home base and can try the same level again.
   - **Lose:** game over.
4. The levels are **Goblin**, then **Orc**, then **Dragon** (the boss). Beat the dragon to win.

## Still to do

- Make swords and shields actually change your stats
- Use defense to block some damage
- Make potions run out when you use them in a fight

## Project structure

Each part of the game has its own folder with its own README explaining what's inside.

```
Project#7-RPG-Game/
├── Main.py           # starts the game – run this file
├── Character/        # the player's character
├── Enemies/          # the enemies you fight
├── Items/            # potions, swords and shields
├── Levels/           # the fights and the home base
├── Misc/             # extra parts of the game, like the shop
└── README.md         # this file
```

Each folder also has an `__init__.py` file. It makes the folder work like the old single file did, so `Main.py` can still write `import Character` and use `Character.Character(...)`.

## How to run

Install **Python 3** from [python.org](https://www.python.org/downloads/), then open a terminal in this folder and run:

```
py Main.py
```

This game only uses Python itself, so there's nothing extra to install.

## What I'm learning

- Using classes to build the character, enemies and items, including inheritance (`goblin` is built from `enemies`)
- Splitting a game into several files and folders and importing between them, e.g. `Misc.entershop(player)`
- Passing the same `player` into each function so health, gold and items carry over
- Game loops with `while True`
- The difference between `break` (leave a loop) and `return` (leave a function and give back a value)
- Making choices with `match`/`case`
- Random numbers with `random.randint` for stats and damage
- Indentation decides what is inside a function or loop
