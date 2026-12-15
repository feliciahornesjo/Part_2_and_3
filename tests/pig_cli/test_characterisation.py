"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_rolling_a_one_loses_the_turn_total_for_both_players(run):
    output = run(["r"], [1, 1])

    assert "You rolled a 1 and lose your turn total." in output
    assert "The computer rolled a 1 and loses its turn total." in output


@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        ("x", "You rolled a 2."),
        ("", "You rolled a 2."),
        ("H", "You hold. Your score is 0."),
        ("h", "You hold. Your score is 0."),
    ],
)
def test_answers_other_than_r_or_h(run, answer, expected):
    output = run([answer], [2, 1])

    assert expected in output


def test_you_win_by_rolling_seventeen_sixes_and_quit(run):
    output = run(["r"] * 17 + ["h", "n"], [6] * 17)

    assert "You win!" in output
    assert "Play again? [y/n]" in output
    assert "Bye!" in output


def test_computer_wins_and_a_new_game_starts(run):
    output = run(["h", "h", "h", "h", "r", "h", "y"], [6] * 21)

    assert "The computer wins." in output
    assert output.count("Pig: the first to 100 wins.") == 2


def test_answer_n_quits_the_game(run):
    output = run(["r"] * 17 + ["h", "n"], [6] * 17)

    assert "You win!" in output
    assert "Bye!" in output
