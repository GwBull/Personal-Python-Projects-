# Project #7 – RPG Game 🚧 *(In progress)*

A text-based RPG (role-playing game) played in the command line, written in Python. You play as a character, fight enemies, rest at a home base and spend gold in a shop.

## Features so far

- A character with health, attack and defence stats, plus gold and an inventory
- Two turn-based fights: attack or run, and the second fight also lets you drink a potion
- A home base where you can rest to heal, visit the shop, go to the next fight or quit
- A shop where you spend gold on potions, swords and shields

## Still to do

- Make the fights use the real enemy (`enemy`) instead of the blueprint (`Enemy`)
- Create the player in `Main.py` and run the levels in order (right now `Main.py` only shows the title screen)
- Make items like swords and shields actually change your stats
- Win or lose depending on how you play

## Project structure

```
Project#7-RPG-Game/
├── Main.py         # starts the game – run this file
├── Character.py    # the player's character
├── Enemies.py      # the enemies you fight
├── Items.py        # items like potions and weapons
├── Levels.py       # the fights and the home base
├── Misc.py         # extra parts of the game, like the shop
└── README.md       # this file
```

Each part of the game lives in its own file, the same way the tools did in my Network Toolkit project. `Main.py` imports what it needs from the other files.

## How to run

Install **Python 3** from [python.org](https://www.python.org/downloads/), then open a terminal in this folder and run:

```
py Main.py
```

This game only uses Python itself, so there's nothing extra to install.

## What I'm learning

- Using classes to build the character, enemies and items (the same idea as `QuizBrain` in Project #5)
- Splitting a game into several files and importing between them, e.g. `Misc.entershop(player)`
- Passing the same `player` into each function so health, gold and items carry over
- Game loops with `while True`, and leaving them with `break`
- Making choices with `match`/`case`
- Indentation decides what is inside a function or loop
