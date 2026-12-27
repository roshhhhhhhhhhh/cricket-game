# Cricket Game

A small hand-cricket project built with Python. It contains a command-line game and an earlier Tkinter desktop interface.

## Features

- Toss to decide who bats first.
- Choose a number from 1 to 6 on each delivery.
- Matching player and computer choices count as a wicket.
- Two innings, with a maximum of 12 balls and 2 wickets per innings.
- The second innings ends early when the chasing side passes the target.
- Command-line match results are appended to a CSV score file.

## Requirements

- Python 3
- Tkinter for the desktop interface (usually included with standard Python installations; some Linux distributions package it separately).

The command-line game and its tests use only Python standard-library modules.

## Running the command-line game

Run from the repository root:

```bash
python game.py
```

## Running the Tkinter interface

```bash
python loginui.py
```

The Tkinter interface is a legacy implementation. Its login/signup flow and parts of its match flow have known issues and have not yet been fully runtime-verified. It currently stores credentials in a local CSV file without password hashing; do not use real or reused passwords.

## Running tests

```bash
python -m unittest discover -s tests -v
```

The automated tests cover the command-line innings logic, input validation, target stopping, match results, and CSV header handling. They do not cover the Tkinter interface.

## Project structure

| File | Purpose |
| --- | --- |
| `game.py` | Command-line hand-cricket game and reusable game functions |
| `GameUI.py` | Legacy Tkinter toss and match interface |
| `loginui.py` | Tkinter sign-in screen |
| `signup.py` | Tkinter sign-up screen |
| `tests/test_game.py` | Unit tests for command-line game logic |
| `cricketscore.csv` | Existing match score history; command-line results append here |
| `gameuserdetails.csv` | Local account data used by the legacy GUI |
| `login (2).png`, `login.jpg`, `login.png` | Existing image assets |

## Data and security notes

- The command-line game appends one match record to `cricketscore.csv` and writes the header only when the file is new or empty.
- The legacy GUI account flow stores credentials in `gameuserdetails.csv` without password hashing. This is not suitable for real accounts.
- CSV files are local application data, not a secure database.
- This project has not been audited or hardened for production use.

## Verification status

The command-line game has unit tests for its core innings and result logic. The Tkinter application still requires manual testing on a machine with a graphical display and Tkinter installed.
