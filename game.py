"""Command-line hand-cricket game."""

import csv
import os
import random

SCORE_FILE = "cricketscore.csv"
BALL_LIMIT = 12
WICKET_LIMIT = 2


def play_innings(batting_side, input_fn=input, output_fn=print, rng=None, target=None):
    """Play one innings and return its score, wickets, and balls faced."""
    rng = rng or random
    runs = 0
    wickets = 0
    balls = 0

    while balls < BALL_LIMIT and wickets < WICKET_LIMIT:
        if target is not None and runs > target:
            break

        try:
            user_choice = int(input_fn("Choose a number from 1 to 6: "))
        except (TypeError, ValueError):
            output_fn("Please enter a whole number from 1 to 6.")
            continue

        if not 1 <= user_choice <= 6:
            output_fn("Please choose a valid value from 1 to 6.")
            continue

        computer_choice = rng.randint(1, 6)
        balls += 1
        output_fn("Your choice: {} | Computer's choice: {}".format(
            user_choice, computer_choice
        ))

        if user_choice == computer_choice:
            wickets += 1
            output_fn("Wicket!")
        else:
            scored = user_choice if batting_side == "Player" else computer_choice
            runs += scored
            output_fn("{} scored {} run(s).".format(batting_side, scored))

        output_fn("Score: {}/{} ({} balls)".format(runs, wickets, balls))

        if balls in (6, 12):
            output_fn("End of over {}.".format(balls // 6))

    return {"runs": runs, "wickets": wickets, "balls": balls}


def determine_result(first_innings, second_innings, first_batter, second_batter):
    """Return a readable result for the two innings."""
    first_runs = first_innings["runs"]
    second_runs = second_innings["runs"]

    if first_runs == second_runs:
        return "Match tied"

    if first_runs > second_runs:
        winner = first_batter
        margin = first_runs - second_runs
        return "{} won by {} run(s)".format(winner, margin)

    winner = second_batter
    wickets_left = WICKET_LIMIT - second_innings["wickets"]
    return "{} won by {} wicket(s)".format(winner, wickets_left)


def save_match_result(first_innings, second_innings, result, filename=SCORE_FILE):
    """Append one match record, writing a header for a new/empty file."""
    needs_header = not os.path.exists(filename) or os.path.getsize(filename) == 0
    with open(filename, "a", newline="", encoding="utf-8") as score_file:
        writer = csv.writer(score_file)
        if needs_header:
            writer.writerow(("1st Innings Score", "2nd Innings Score", "Match result"))
        writer.writerow((first_innings["runs"], second_innings["runs"], result))


def main():
    print("WELCOME TO CRICKET GAME")
    print(
        "\nRULES\n"
        "1. Choose a number from 1 to 6 on each ball.\n"
        "2. If both choices match, the batter is out.\n"
        "3. Each innings has up to 12 balls and 2 wickets.\n"
        "4. The side with the higher score wins."
    )

    while True:
        try:
            toss_choice = int(input("\nToss: 1 for Heads, 2 for Tails: "))
            if toss_choice in (1, 2):
                break
        except ValueError:
            pass
        print("Please enter 1 or 2.")

    toss_result = random.randint(1, 2)
    if toss_choice == toss_result:
        print("You won the toss.")
        while True:
            decision = input("Choose bat or ball: ").strip().lower()
            if decision in ("bat", "ball"):
                break
            print("Please enter 'bat' or 'ball'.")
        first_batter = "Player" if decision == "bat" else "Computer"
    else:
        print("You lost the toss.")
        first_batter = random.choice(("Player", "Computer"))
        print("Computer chose {}.".format(
            "bat" if first_batter == "Computer" else "ball"
        ))

    second_batter = "Computer" if first_batter == "Player" else "Player"

    print("\nFIRST INNINGS: {}".format(first_batter))
    first_innings = play_innings(first_batter)
    print("\nFirst innings: {}/{}".format(
        first_innings["runs"], first_innings["wickets"]
    ))

    print("\nSECOND INNINGS: {}".format(second_batter))
    second_innings = play_innings(second_batter, target=first_innings["runs"])
    print("\nSecond innings: {}/{}".format(
        second_innings["runs"], second_innings["wickets"]
    ))

    result = determine_result(
        first_innings, second_innings, first_batter, second_batter
    )
    print("\nMATCH RESULT: {}".format(result))
    save_match_result(first_innings, second_innings, result)
    print("Match result saved to {}.".format(SCORE_FILE))


if __name__ == "__main__":
    main()
