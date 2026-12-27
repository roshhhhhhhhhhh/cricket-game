import csv
import tempfile
import unittest
from pathlib import Path

from game import determine_result, play_innings, save_match_result


class FixedRandom:
    def __init__(self, values):
        self.values = iter(values)

    def randint(self, _minimum, _maximum):
        return next(self.values)


class PlayInningsTests(unittest.TestCase):
    def test_matching_choices_are_wickets(self):
        prompts = iter(["3", "4"])
        result = play_innings(
            "Player",
            input_fn=lambda _prompt: next(prompts),
            output_fn=lambda _message: None,
            rng=FixedRandom([3, 4]),
        )
        self.assertEqual(result, {"runs": 0, "wickets": 2, "balls": 2})

    def test_player_scores_their_choice(self):
        prompts = iter(["2", "5"])
        result = play_innings(
            "Player",
            input_fn=lambda _prompt: next(prompts),
            output_fn=lambda _message: None,
            rng=FixedRandom([6, 1]),
        )
        self.assertEqual(result, {"runs": 7, "wickets": 0, "balls": 2})

    def test_computer_scores_its_choice(self):
        prompts = iter(["2", "5"])
        result = play_innings(
            "Computer",
            input_fn=lambda _prompt: next(prompts),
            output_fn=lambda _message: None,
            rng=FixedRandom([6, 1]),
        )
        self.assertEqual(result, {"runs": 7, "wickets": 0, "balls": 2})

    def test_invalid_input_does_not_consume_a_ball(self):
        prompts = iter(["abc", "0", "4"])
        result = play_innings(
            "Player",
            input_fn=lambda _prompt: next(prompts),
            output_fn=lambda _message: None,
            rng=FixedRandom([2]),
        )
        self.assertEqual(result, {"runs": 4, "wickets": 0, "balls": 1})

    def test_innings_stops_when_target_is_passed(self):
        prompts = iter(["6", "5"])
        result = play_innings(
            "Player",
            input_fn=lambda _prompt: next(prompts),
            output_fn=lambda _message: None,
            rng=FixedRandom([1, 2]),
            target=4,
        )
        self.assertEqual(result, {"runs": 6, "wickets": 0, "balls": 1})


class ResultAndStorageTests(unittest.TestCase):
    def test_tie(self):
        innings = {"runs": 10, "wickets": 1, "balls": 12}
        self.assertEqual(
            determine_result(innings, innings, "Player", "Computer"),
            "Match tied",
        )

    def test_first_batter_wins_by_runs(self):
        first = {"runs": 12, "wickets": 1, "balls": 12}
        second = {"runs": 8, "wickets": 2, "balls": 10}
        self.assertEqual(
            determine_result(first, second, "Player", "Computer"),
            "Player won by 4 run(s)",
        )

    def test_second_batter_wins_by_wickets(self):
        first = {"runs": 8, "wickets": 2, "balls": 12}
        second = {"runs": 9, "wickets": 1, "balls": 8}
        self.assertEqual(
            determine_result(first, second, "Player", "Computer"),
            "Player won by 1 wicket(s)",
        )

    def test_csv_header_is_written_once(self):
        first = {"runs": 10, "wickets": 1, "balls": 12}
        second = {"runs": 8, "wickets": 2, "balls": 12}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scores.csv"
            save_match_result(first, second, "Player won by 2 run(s)", path)
            save_match_result(first, second, "Player won by 2 run(s)", path)
            with path.open(newline="", encoding="utf-8") as score_file:
                rows = list(csv.reader(score_file))
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0][0], "1st Innings Score")


if __name__ == "__main__":
    unittest.main()
