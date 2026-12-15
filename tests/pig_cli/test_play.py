import pytest

from pig_cli.play import (
    computer_turn,
    computer_wants_to_roll,
    human_turn,
    is_hold,
    play,
)


def answers(*replies):
    """Return a function that provides the replies in order."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    """Return a function that provides the dice values in order."""
    queue = list(values)
    return lambda: queue.pop(0)


@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        ("h", True),
        ("H", True),
        (" h ", True),
        ("r", False),
        ("x", False),
        ("", False),
    ],
)
def test_is_hold(answer, expected):
    assert is_hold(answer) == expected


@pytest.mark.parametrize(
    ("score", "turn_total", "expected"),
    [
        (0, 19, True),
        (0, 20, False),
        (94, 5, True),
        (95, 5, False),
        (100, 0, False),
    ],
)
def test_computer_wants_to_roll(score, turn_total, expected):
    assert computer_wants_to_roll(score, turn_total) == expected


def test_human_turn_rolls_and_holds():
    ask = answers("r", "r", "h")
    roll = dice(3, 4)
    output = []

    score = human_turn(10, roll=roll, say=output.append, ask=ask)

    assert score == 17
    assert output == [
        "You rolled a 3.",
        "You rolled a 4.",
        "You hold. Your score is 17.",
    ]


def test_human_turn_loses_turn_total_when_rolling_one():
    ask = answers("r", "r")
    roll = dice(4, 1)
    output = []

    score = human_turn(10, roll=roll, say=output.append, ask=ask)

    assert score == 10
    assert output == [
        "You rolled a 4.",
        "You rolled a 1 and lose your turn total.",
    ]


def test_computer_turn_rolls_until_its_limit():
    roll = dice(6, 6, 6, 6)
    output = []

    score = computer_turn(10, roll=roll, pause=0, say=output.append)

    assert score == 34
    assert output == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer holds. Its score is 34.",
    ]


def test_computer_turn_loses_turn_total_when_rolling_one():
    roll = dice(6, 1)
    output = []

    score = computer_turn(10, roll=roll, pause=0, say=output.append)

    assert score == 10
    assert output == [
        "The computer rolled a 6.",
        "The computer rolled a 1 and loses its turn total.",
    ]


def test_computer_turn_does_not_roll_when_at_goal():
    roll = dice(6)
    output = []

    score = computer_turn(100, roll=roll, pause=0, say=output.append)

    assert score == 100
    assert output == [
        "The computer holds. Its score is 100.",
    ]


def test_computer_turn_does_not_roll_at_its_limit():
    roll = dice(6, 6, 6, 6)
    output = []

    score = computer_turn(0, roll=roll, pause=0, say=output.append)

    assert score == 24
    assert output == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer holds. Its score is 24.",
    ]


def test_play_returns_you_when_you_win():
    ask = answers(*(["r"] * 17 + ["h"]))
    roll = dice(*([6] * 17))
    output = []

    winner = play(roll=roll, pause=0, say=output.append, ask=ask)

    assert winner == "you"
    assert "You win!" in output


def test_play_returns_computer_when_computer_wins():
    ask = answers("h", "h", "h", "h", "r", "h")
    roll = dice(*([6] * 21))
    output = []

    winner = play(roll=roll, pause=0, say=output.append, ask=ask)

    assert winner == "computer"
    assert "The computer wins." in output
