import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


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
