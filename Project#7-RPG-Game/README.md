# Project #7 – RPG Game 🚧 *(Just started)*

A text-based RPG (role-playing game) played in the command line, written in Python. You play as a character, fight enemies and collect items.

## Planned features

- Create a character with health and attack stats
- Fight enemies in turn-based battles
- Find and use items such as potions and weapons
- Win or lose depending on how you play

## Project structure

```
Project#7-RPG-Game/
├── Main.py         # starts the game – run this file
├── Character.py    # the player's character
├── Enemies.py      # the enemies you fight
├── Items.py        # items like potions and weapons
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
- Splitting a game into several files and importing between them
- Game loops with `while True`
- Making choices with `match`/`case`
