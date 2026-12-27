# Cricket Game

A small hand-cricket game built with Python. The repository contains a command-line version and a Tkinter-based desktop interface.

## Features

- Toss to decide who bats first.
- Choose a number from 1 to 6 on each delivery.
- Matching player and computer choices count as a wicket.
- Two innings, with a 12-ball limit and two wickets per innings.
- Match results can be appended to a CSV score file.

## Requirements

- Python 3
- Tkinter for the desktop interface (usually included with standard Python installations; some Linux distributions package it separately).

The game uses Python standard-library modules. No third-party Python packages are declared.

## Running the game

Run commands from the repository root so the CSV files and image assets can be found using their relative paths.

### Command-line version

```bash
python game.py
```

### Tkinter interface

```bash
python loginui.py
```

The GUI flow uses the CSV account file described below. The current GUI login and match flow has known issues and has not yet been runtime-verified; treat it as an existing student project rather than a production-ready application.

## Project structure

| File | Purpose |
| --- | --- |
| `game.py` | Command-line hand-cricket game |
| `GameUI.py` | Tkinter toss and match interface |
| `loginui.py` | Tkinter sign-in screen |
| `signup.py` | Tkinter sign-up screen |
| `cricketscore.csv` | Stored match scores and results |
| `gameuserdetails.csv` | Local account data used by the GUI |
| `login (2).png`, `login.jpg`, `login.png` | Existing image assets |

## Data and security notes

- Match results are appended to `cricketscore.csv`.
- The GUI account flow currently stores credentials in `gameuserdetails.csv` without password hashing. Do not use real or reused passwords.
- The CSV files are local application data, not a secure database.
- This project has not been audited or hardened for multi-user or production use.

## Verification status

The repository has not yet been supplied with an automated test suite or CI workflow. The source has been inspected, but application startup, GUI interaction, and complete match flows still need to be tested on a machine with Python and Tkinter installed.
