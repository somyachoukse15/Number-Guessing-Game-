# Number Guessing Game

A beginner-friendly command-line game written in Python. The computer selects a random number, and the player tries to guess it within a limited number of valid attempts.

## Features

- Random secret number for every round
- Higher/lower hints after each valid guess
- Input validation for non-numeric and out-of-range entries
- Invalid entries do not use up a guess
- Replay option
- Simple round and win summary

## Requirements

- Python 3

## Run locally

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python game.py
```

## How to play

1. The computer chooses a number between 1 and 20.
2. Enter a whole number when prompted.
3. Follow the higher/lower hint.
4. You have five valid guesses to find the number.
5. Choose whether to play another round.

## Customization

You can change the game settings at the top of `game.py`:

- `LOWER_BOUND`: smallest possible secret number
- `UPPER_BOUND`: largest possible secret number
- `MAX_ATTEMPTS`: number of valid guesses per round

## Concepts practised

Python functions, loops, conditionals, input validation, the `random` module and basic program flow.
