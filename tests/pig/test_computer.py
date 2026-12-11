"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [ ] 1. HoldAt(20) rolls when the turn total is 0
# [ ] 2. HoldAt(20) holds when the turn total is 20
# [ ] 3. HoldAt(20) rolls when the turn total is 19, and holds at 25
# [ ] 4. the limit is 20 by default
# [ ] 5. the limit can be chosen: HoldAt(10) holds at 10
# [ ] 6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
# [ ] 7. rolls when holding is one short of winning: score 95, turn total 4
#
# play_turn
# [ ] 8. rolls until the strategy holds, then holds
# [ ] 9. stops on a 1
# [ ] 10. returns the values it rolled
# [ ] 11. can win the game
# [ ] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)


@pytest.mark.parametrize(
    ("turn_total", "expected"),
    [
        (19, True),
        (20, False),
        (25, False),
    ],
)
def test_hold_at_20_decides_whether_to_roll_based_on_turn_total(game, turn_total, expected):
    strategy = HoldAt(20)
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) is expected


def test_hold_at_default_limit_is_20():
    strategy = HoldAt()

    assert strategy.limit == 20


def test_hold_at_10_holds_at_10(game):
    strategy = HoldAt(10)
    game.turn_total = 10
    assert not strategy.wants_to_roll(game)


def test_hold_at_holds_when_holding_wins(game):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


def test_hold_at_rolls_when_holding_is_one_short_of_winning(game):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = 4

    assert strategy.wants_to_roll(game)


def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


def test_play_turn_stops_on_a_1(game, fake_die):
    game.die = fake_die(5, 1)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


def test_play_turn_returns_the_values_it_rolled(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    result = play_turn(game, HoldAt(20))

    assert result == [6, 6, 6, 4]


def test_play_turn_can_win_the_game(game, fake_die):
    game.scores["Ada"] = 95
    game.die = fake_die(6)

    play_turn(game, HoldAt(20))

    assert game.winner == "Ada"
    assert game.is_over()


def test_two_computer_players_play_a_whole_game(game):
    players = {
        "Ada": HoldAt(20),
        "Bo": HoldAt(25),
    }

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.winner in players
    assert game.scores[game.winner] >= game.goal
